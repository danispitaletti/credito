---
name: estilo-vinci
description: ESTILO VINCI — edição de Reel 9:16 da Dani (@dani.defibit) em formato de LISTA NUMERADA ("5 previsões", "3 erros"…): ela falando para a câmera com cortes secos, cabeçalho no gancho, legenda pequena de 2 a 4 palavras no meio da tela e rajadas de B-roll em tela cheia que mostram exatamente o que ela diz, terminando em oferta + "comenta PALAVRA". Use quando a Dani disser "estilo Vinci", "edição Vinci", "estilo previsões", "estilo lista com B-roll" ou mandar um bruto pedindo esse formato.
---

# ESTILO VINCI

Baseado no Reel "5 previsões para 2027, parte 1" (decupagem completa em `DECUPAGEM.md`, nesta pasta: leia antes da primeira edição).
Script: `scripts/vinci.py`, nesta pasta (o caminho aparece quando a skill é carregada). Precisa de ffmpeg e faster-whisper (instale se faltar: `pip install faster-whisper`).

## Ficha do estilo (não mudar sem a Dani pedir)
- 9:16, 1080×1920, 30 fps. Duração alvo 60–80 s.
- **Ritmo:** uma troca de imagem a cada ~1,8 s. **B-roll ≈ 30% do tempo.** Nenhuma pausa maior que 0,25 s.
- **Cabeçalho** só no gancho (0–5 s): "PARTE 1" pequeno + tema maior, branco negrito, no topo. Some no primeiro punch-in.
- **Legenda:** branca, sem caixa, sombra leve, 2 a 4 palavras, centro da tela (~52% da altura), texto igual à fala.
- **Título do item** com ordinal quando ela diz o número ("2º Human Taste"). Ela mostra o número com os dedos.
- **B-roll literal**, tela cheia, zoom lento, em rajadas de 2 a 4 imagens de ~1–1,5 s no meio de cada item. A conclusão de cada item volta para o rosto.
- **Final (oferta + CTA) sem B-roll**, só ela. Se houver objeto no gancho, ele volta no CTA.

## Roteiro (se a Dani pedir ajuda com o texto)
1. **Gancho (5 s):** prazo ou número + promessa + "parte 1". Ex.: "Faltam 15 dias para 2027 e essas são as 5 previsões para você não perder dinheiro em cripto no ano que vem, parte 1."
2. **3 a 5 itens** de 8 a 13 s: nome do item → explicação em 1 ou 2 frases com imagens concretas → conclusão.
3. **O último item vira ponte para a oferta** (ex.: urgência real → "e essa aqui é muito real").
4. **CTA:** "Comenta PALAVRA que eu te mando o link." (Regra da Dani: todo comentário é respondido no direct.)

## Vídeo gerado no HeyGen (avatar da Dani)
Quando o vídeo for feito pelo HeyGen em vez de gravado, ler **`HEYGEN.md`** (nesta pasta): tabela de posições, cenários, ângulos e gestos de cada bloco, um vídeo do HeyGen por bloco, e o comando `juntar` para emendar. Depois segue o passo a passo abaixo normalmente.

## Orientação de gravação para a Dani (quando ela mesma grava)
- Um objeto ligado ao tema para o gancho e o CTA (ex.: ampulheta para prazo).
- Grave cada item num ângulo ou canto diferente (plano médio, mais perto de lado, outra parede).
- Ao dizer o número do item, mostre com os dedos. Faça alguns gestos para a câmera (viram punch-in).

## Passo a passo da edição
Pasta de trabalho: `W=$(mktemp -d /tmp/vinci.XXXXXX)`. S = caminho de `scripts/vinci.py`.

0. **Se veio do HeyGen:** emendar os blocos primeiro — `python3 $S juntar $W/bruto.mp4 bloco01.mp4 bloco02.mp4 …`.
1. **Transcrever o bruto:** `python3 $S transcrever BRUTO.mp4 $W/bruto.json`.
2. **Escolher os trechos:** ler a transcrição. Ficar com a **melhor tentativa de cada frase** (cortar repetições, autocorreções, "éé", respirações). Escrever `$W/cortes.json` como `[[ini,fim],…]` em segundos, com ~0,05 s de folga em cada ponta. Depois: `python3 $S cortar BRUTO.mp4 $W/cortes.json $W/corte.mp4`.
3. **Transcrever o corte:** `python3 $S transcrever $W/corte.mp4 $W/palavras.json`. **Corrigir no JSON** os nomes que o Whisper erra (DeFi, Bitcoin, USDT, OKX, Kiwify, defibit, nomes de pessoas) sem mudar os tempos.
4. **Planejar o B-roll:** para cada item, achar as palavras concretas (objeto, lugar, ação) e decidir 2 a 4 imagens, uma por bloco de fala. Gerar as imagens no visual defibit (skill `gerador-2`, ou Kairogen `generate_image`, 9:16) ou usar vídeo curto. Gravação de tela real quando ela citar app ou corretora. Nunca pôr número na tela que ela não falou.
5. **Escrever `$W/plano.json`:**
   ```json
   {"cabecalho": {"linha1": "PARTE 1", "linha2": "Previsões pra 2027", "fim": 5.0},
    "punch_in": [{"ini": 5.0, "fim": 5.8, "zoom": 1.25}],
    "brolls": [{"ini": 7.4, "fim": 9.0, "arquivo": "broll/01.jpg"}],
    "titulos": [{"ini": 18.6, "fim": 20.0, "texto": "2º Human Taste"}],
    "musica": {"arquivo": "trilha.mp3", "volume": 0.10}}
   ```
   Tempos são do `corte.mp4`. Caminhos relativos partem da pasta do plano. B-roll começa e termina junto com um bloco de legenda.
6. **Montar:** `python3 $S montar $W/corte.mp4 $W/palavras.json $W/plano.json $W/final.mp4`. A fonte padrão é Inter SemiBold; para outra: `VINCI_FONTE="Montserrat SemiBold"`.
7. **Conferência final (obrigatória):** transcrever `final.mp4` de novo e comparar com o corte (nenhuma palavra perdida). Tirar 1 imagem por segundo e olhar: legenda legível, nada cobrindo o rosto, nenhuma imagem preta, B-roll batendo com a fala, cabeçalho só no gancho. Contar as trocas (alvo ~1 a cada 1,8 s) e a porcentagem de B-roll (~30%).
8. **Entregar** o vídeo para a Dani com uma lista curta do que ela deve conferir. Ajuste pedido com tempo ("aos 0:12 tira essa imagem") muda só aquele trecho do plano e remonta. Só agendar no Metricool depois do "APROVADO" dela (sem publicação automática, para ela pôr o link).
9. Apagar a pasta de trabalho no final: `rm -rf "$W"`.
