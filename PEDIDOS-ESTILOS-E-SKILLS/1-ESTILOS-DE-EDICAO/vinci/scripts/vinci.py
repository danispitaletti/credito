#!/usr/bin/env python3
"""Ferramentas do ESTILO VINCI (lista numerada + B-roll em tela cheia + legenda curta).

  python3 vinci.py transcrever VIDEO palavras.json      # fala com o tempo de cada palavra
  python3 vinci.py cortar VIDEO cortes.json corte.mp4   # mantém só os trechos [ini,fim] de cortes.json
  python3 vinci.py montar corte.mp4 palavras.json plano.json final.mp4
  python3 vinci.py juntar bruto.mp4 bloco01.mp4 bloco02.mp4 ...   # emenda os blocos do HeyGen (1080x1920, 30 fps)

plano.json (todos os campos são opcionais, menos nada):
{
  "cabecalho": {"linha1": "PARTE 1", "linha2": "Previsões pra 2027", "fim": 5.2},
  "brolls": [{"ini": 7.5, "fim": 8.9, "arquivo": "broll/ia-meta.jpg"}],   # imagem ou vídeo, tela cheia
  "punch_in": [{"ini": 5.0, "fim": 5.8, "zoom": 1.25}],                   # zoom de corte no rosto
  "titulos": [{"ini": 18.7, "fim": 20.0, "texto": "2º Human Taste"}],     # troca a legenda nesse trecho
  "musica": {"arquivo": "musica.mp3", "volume": 0.12}
}
"""
import json, subprocess, sys, os, wave, tempfile

W, H, FPS = 1080, 1920, 30
FONTE = os.environ.get("VINCI_FONTE", "Inter SemiBold")

def sh(cmd):
    subprocess.run(cmd, check=True)

def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True).stdout
    return float(out.strip())

# ---------- 1. transcrever ----------
def transcrever(video, saida):
    import numpy as np
    from faster_whisper import WhisperModel
    with tempfile.TemporaryDirectory() as t:
        wav = os.path.join(t, "a.wav")
        sh(["ffmpeg", "-loglevel", "error", "-y", "-i", video, "-vn", "-ac", "1", "-ar", "16000", wav])
        w = wave.open(wav)
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    m = WhisperModel(os.environ.get("VINCI_MODELO", "small"), device="cpu", compute_type="int8")
    segs, info = m.transcribe(a, word_timestamps=True, vad_filter=True,
                              language=os.environ.get("VINCI_IDIOMA", "pt"))
    palavras = []
    for s in segs:
        for x in s.words:
            palavras.append({"p": x.word.strip(), "ini": round(x.start, 2), "fim": round(x.end, 2)})
    json.dump(palavras, open(saida, "w"), ensure_ascii=False, indent=0)
    for x in palavras:
        print(f'{x["ini"]:6.2f} {x["p"]}')

# ---------- 2. cortar ----------
def cortar(video, cortes_json, saida):
    cortes = json.load(open(cortes_json))
    v = "".join(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS[v{i}];" for i, (a, b) in enumerate(cortes))
    au = "".join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b-a-0.02:.3f}:d=0.02[a{i}];"
                 for i, (a, b) in enumerate(cortes))
    cc = "".join(f"[v{i}][a{i}]" for i in range(len(cortes)))
    fg = v + au + f"{cc}concat=n={len(cortes)}:v=1:a=1[v][a]"
    sh(["ffmpeg", "-loglevel", "error", "-y", "-i", video, "-filter_complex", fg, "-map", "[v]", "-map", "[a]",
        "-r", str(FPS), "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-c:a", "aac", "-b:a", "192k", saida])

# ---------- juntar (blocos do HeyGen) ----------
def juntar(saida, *blocos_mp4):
    ins, fg = [], []
    for i, b in enumerate(blocos_mp4):
        ins += ["-i", b]
        fg.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS}[v{i}];"
                  f"[{i}:a]aresample=48000,aformat=channel_layouts=mono[a{i}]")
    cc = "".join(f"[v{i}][a{i}]" for i in range(len(blocos_mp4)))
    fg.append(f"{cc}concat=n={len(blocos_mp4)}:v=1:a=1[v][a]")
    sh(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", ";".join(fg), "-map", "[v]", "-map", "[a]",
        "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-c:a", "aac", "-b:a", "192k", saida])
    print("pronto:", saida)

# ---------- 3. montar ----------
def blocos(palavras, max_pal=4, max_dur=1.4):
    """Junta palavras em blocos curtos (2 a 4 palavras), quebrando em pontuação."""
    out, cur = [], []
    for w in palavras:
        cur.append(w)
        fim_frase = w["p"][-1:] in ".,!?;:"
        if fim_frase or len(cur) >= max_pal or (cur[-1]["fim"] - cur[0]["ini"]) >= max_dur:
            out.append(cur); cur = []
    if cur: out.append(cur)
    res = []
    for i, b in enumerate(out):
        txt = " ".join(x["p"] for x in b).strip(" ,.;:")
        ini = b[0]["ini"]
        fim = out[i + 1][0]["ini"] if i + 1 < len(out) else b[-1]["fim"] + 0.3
        res.append({"ini": ini, "fim": max(fim, ini + 0.25), "texto": txt})
    return res

def t_ass(s):
    s = max(0, s); h = int(s // 3600); m = int(s % 3600 // 60)
    return f"{h}:{m:02d}:{s % 60:05.2f}"

def gerar_ass(palavras, plano, caminho):
    leg = blocos(palavras)
    for t in plano.get("titulos", []):          # títulos substituem a legenda no trecho
        leg = [b for b in leg if b["fim"] <= t["ini"] or b["ini"] >= t["fim"]]
        leg.append({"ini": t["ini"], "fim": t["fim"], "texto": t["texto"]})
    leg.sort(key=lambda b: b["ini"])
    f = H / 1280  # escala a partir do original 720x1280
    linhas = [
        "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, Alignment, "
        "MarginL, MarginR, MarginV, BorderStyle, Outline, Shadow",
        # legenda: branca, sem caixa, sombra leve, centro da tela (~52% da altura)
        f"Style: Leg,{FONTE},{int(30*f)},&H00FFFFFF,&H00000000,&H64000000,0,5,60,60,0,1,{0.6*f:.1f},{1.2*f:.1f}",
        f"Style: Cab1,{FONTE},{int(30*f)},&H00FFFFFF,&H00000000,&H64000000,-1,8,60,60,{int(110*f)},1,0,{1.5*f:.1f}",
        f"Style: Cab2,{FONTE},{int(44*f)},&H00FFFFFF,&H00000000,&H64000000,-1,8,60,60,{int(158*f)},1,0,{1.5*f:.1f}",
        "", "[Events]", "Format: Layer, Start, End, Style, Text",
    ]
    y = int(H * 0.52)
    for b in leg:
        linhas.append(f"Dialogue: 1,{t_ass(b['ini'])},{t_ass(b['fim'])},Leg,"
                      f"{{\\pos({W//2},{y})\\fad(40,0)}}{b['texto']}")
    c = plano.get("cabecalho")
    if c:
        linhas.append(f"Dialogue: 2,{t_ass(0)},{t_ass(c['fim'])},Cab1,{c.get('linha1','')}")
        linhas.append(f"Dialogue: 2,{t_ass(0)},{t_ass(c['fim'])},Cab2,{c.get('linha2','')}")
    open(caminho, "w", encoding="utf-8").write("\n".join(linhas) + "\n")

def montar(video, palavras_json, plano_json, saida):
    palavras = json.load(open(palavras_json))
    plano = json.load(open(plano_json)) if os.path.exists(plano_json) else {}
    base = os.path.dirname(os.path.abspath(plano_json))
    D = dur(video)
    with tempfile.TemporaryDirectory() as t:
        ass = os.path.join(t, "leg.ass")
        gerar_ass(palavras, plano, ass)
        ins = ["-i", video]
        fg = [f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS}[base]"]
        last = "base"
        # punch-in: zoom de corte (sem animação) nos trechos pedidos
        for i, p in enumerate(plano.get("punch_in", [])):
            z = p.get("zoom", 1.25)
            fg.append(f"[{last}]split[pa{i}][pb{i}];[pb{i}]scale={int(W*z)}:{int(H*z)},crop={W}:{H}[pz{i}];"
                      f"[pa{i}][pz{i}]overlay=enable='between(t,{p['ini']},{p['fim']})'[pi{i}]")
            last = f"pi{i}"
        n = 1
        for i, b in enumerate(plano.get("brolls", [])):
            arq = b["arquivo"] if os.path.isabs(b["arquivo"]) else os.path.join(base, b["arquivo"])
            d = b["fim"] - b["ini"]
            img = arq.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
            ins += (["-loop", "1", "-t", f"{d:.2f}", "-i", arq] if img else ["-t", f"{d:.2f}", "-i", arq])
            frames = max(1, int(d * FPS))
            # tela cheia (cobre 9:16) + zoom lento de 100% a 108% (Ken Burns)
            fg.append(f"[{n}:v]scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
                      f"zoompan=z='1+0.08*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},"
                      f"setsar=1,setpts=PTS-STARTPTS+{b['ini']}/TB[b{i}];"
                      f"[{last}][b{i}]overlay=eof_action=pass:enable='between(t,{b['ini']},{b['fim']})'[o{i}]")
            last = f"o{i}"; n += 1
        fg.append(f"[{last}]ass='{ass}'[vout]")
        amap = "0:a"
        mus = plano.get("musica")
        if mus:
            arq = mus["arquivo"] if os.path.isabs(mus["arquivo"]) else os.path.join(base, mus["arquivo"])
            ins += ["-stream_loop", "-1", "-i", arq]
            fg.append(f"[{n}:a]volume={mus.get('volume',0.12)},atrim=0:{D:.2f},afade=t=out:st={D-1.5:.2f}:d=1.5[m];"
                      f"[0:a][m]amix=inputs=2:duration=first:normalize=0[aout]")
            amap = "[aout]"
        sh(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", ";".join(fg),
            "-map", "[vout]", "-map", amap, "-t", f"{D:.2f}", "-r", str(FPS),
            "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", saida])
    print("pronto:", saida)

if __name__ == "__main__":
    cmd, *a = sys.argv[1:]
    {"transcrever": transcrever, "cortar": cortar, "montar": montar, "juntar": juntar}[cmd](*a)
