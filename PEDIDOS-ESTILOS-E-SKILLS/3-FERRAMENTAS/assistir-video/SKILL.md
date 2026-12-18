---
name: assistir-video
description: Assiste um vídeo para a Dani — link (YouTube, Instagram, TikTok) ou arquivo de vídeo. Baixa com yt-dlp, transcreve com Whisper no idioma do vídeo, tira 1 frame a cada 10 s com ffmpeg e lê o que aparece na tela. Entrega resumo, passo a passo, ferramentas/links e o que aparece na tela. Use quando ela mandar um link ou arquivo de vídeo e pedir "assiste", "assistir-video", "aprenda", "analisa a informação", "resume esse vídeo", "o que ele ensina".
---

# assistir-video

Foco: o CONTEÚDO (o que o vídeo ensina, para a Dani aplicar). Não analisar edição, gancho ou cortes, a não ser que ela peça.

## 1. Rodar o script

O script fica em `scripts/assistir.sh`, dentro da pasta desta skill (o caminho da pasta aparece quando a skill é carregada).

```bash
WORK=$(mktemp -d /tmp/assistir-video.XXXXXX)
bash "<pasta desta skill>/scripts/assistir.sh" "<link ou caminho do arquivo>" "$WORK" 10
```

O script instala o que faltar (ffmpeg, yt-dlp, faster-whisper — o Whisper local e gratuito), baixa o vídeo, gera
`$WORK/transcricao.txt` (com idioma detectado e minutagem), `$WORK/frames/f_NNN.jpg` (1 a cada 10 s) e imprime título, autor e legenda do post quando for link.
Para vídeo longo (mais de 15 min) use 20 ou 30 s em vez de 10, para não ler centenas de imagens.

**Se o download falhar** (o YouTube costuma bloquear servidores na nuvem com "403 Forbidden"):
1. Para YouTube, tentar a transcrição pelo Algrow (`fetch_transcript` / `download_video`) e seguir só com o texto.
2. Senão, pedir à Dani o arquivo do vídeo (ela pode mandar pelo app) e rodar o script com o caminho do arquivo.
Não tentar contornar o bloqueio de outras formas.

## 2. Ler

- Ler `transcricao.txt` inteiro.
- Abrir cada frame com a ferramenta Read (ela mostra a imagem). Anotar o segundo aproximado: frame N ≈ 1 + (N-1)×10 s.
- Copiar exatamente comandos, códigos, links, nomes de ferramentas e textos que aparecem na tela.

## 3. Entregar (em português, simples)

1. **Resumo** — o que o vídeo ensina, em poucas linhas.
2. **Passo a passo** — o que foi ensinado, na ordem.
3. **Ferramentas e links citados** — falados ou na tela. Dizer se é pago, se parece publi, e se a promessa é verdade/possível para a Dani.
4. **O que aparece na tela** — códigos, comandos, telas e textos, com o minuto.

Se ela pedir outro formato (resumo de 10 linhas, só comandos, comparar vários vídeos, virar skill), seguir o pedido.

## 4. Limpar

```bash
rm -rf "$WORK"
```
Sempre no final, mesmo se algo falhar.
