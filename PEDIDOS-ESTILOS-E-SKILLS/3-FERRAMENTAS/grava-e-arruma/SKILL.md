---
name: grava-e-arruma
description: SKILL CLAUDE — a Dani (@dani.defibit) grava um vídeo cru no celular, do jeito que estiver (sem maquiagem, roupa de casa), e o Claude devolve o MESMO vídeo com ela arrumada (look e maquiagem aprovados), mantendo cenário, gestos, boca e a voz real dela. Método da @amanda.schuab: edição de vídeo por IA que só muda a aparência (Kling video edit / KairoClone troca), sem app de edição e sem ela escrever prompt. Alternativa mais realista ao avatar do HeyGen. Use quando a Dani disser "skill Claude", "estilo Claude", "me arruma no vídeo", "grava e arruma", "troca minha roupa no vídeo", "passa maquiagem no vídeo" ou mandar um vídeo cru pedindo para deixá-la pronta.
---

# Skill Claude — grava cru, sai arrumada

Origem: Reel da @amanda.schuab (18/12/2026). Ela gravou desarrumada e pediu ao Claude, via conector de IA, para deixá-la pronta no vídeo. A ferramenta escolhida foi o editor de vídeo do Kling, que mantém o vídeo base e muda só o pedido.

## Por que funciona
- É o vídeo REAL da Dani: a voz, a entonação, os gestos e o cenário são dela. Por isso parece muito mais natural que um avatar.
- A IA só troca o que foi pedido: roupa, cabelo e maquiagem leve.
- A Dani não escreve prompt nenhum. O Claude monta tudo.

## Quando usar (e quando não)
- USE quando a Dani topar gravar no celular, mesmo cru. É o melhor caminho para vídeo de rosto, opinião e bastidor.
- NÃO serve se ela não quiser gravar nada. Aí o caminho continua sendo o avatar do HeyGen (com a regra do editor de variar o tom por bloco).

## Passo a passo
1. **Receber o vídeo cru**: 9:16, até ~30 s por trecho (vídeo longo é dividido em trechos e juntado no fim). Ela deve gravar com luz de frente, celular parado e sem tampar o rosto com a mão.
2. **Escolher o look**: a Dani manda a foto de um look (ou escolhe um da marca: preto/terracota/dourado da defibit). Maquiagem padrão: "base e blush leves, natural".
3. **Prévia em foto (barata)**: pegar 1 quadro do vídeo (ffmpeg), gerar a imagem dela com o look e a maquiagem (edição de imagem mantendo o rosto). Mostrar e esperar o "aprovado". Ajustar até aprovar.
4. **Orçamento antes de gastar**: conferir o custo do vídeo no conector (estimate_cost / kairo_clone_quote / tabela do modelo) e mostrar em créditos. Só seguir com o "sim" dela.
5. **Gerar o vídeo**, usando a foto aprovada como referência:
   - Kairogen → KairoClone **troca (swap)**, wardrobe=reference, com a foto aprovada como @Imagem 1. O clipe mantém cenário, luz, câmera, boca e áudio. Marcar o consentimento só porque a pessoa da foto é a própria Dani.
   - ou Magnific/Kling **video edit**, se esse conector estiver ligado.
   - Conferir antes as ferramentas disponíveis (ex.: kairo_clone_capabilities) e usar a que mantém o vídeo base. Nunca gerar um vídeo novo do zero (text_to_video), porque perde a voz e os gestos reais.
6. **Conferir**: rosto igual ao dela, boca sincronizada, sem roupa "piscando" entre quadros, mãos normais. Se falhar, avisar a Dani e perguntar antes de gastar de novo (nada de repetir sozinho).
7. **Entregar** o vídeo arrumado como "bruto". Depois disso aplica-se a skill de edição que ela escolher (Tay, Sardinha, Thiago, Escolinha...). Cada skill é separada.

## Regras da Dani
- Nunca publicar sozinho. Reels vão ao Metricool com publicação automática desligada e CTA "comenta CARTEIRA", e também para YouTube e TikTok.
- Uma geração paga por pedido. Segunda versão só se ela pedir.
- Nunca recomendar corretora centralizada no conteúdo.

## Custo (comparação honesta)
- Prévia em foto: poucos créditos. O caro é o vídeo, cobrado por segundo.
- Comparar sempre com o HeyGen antes do primeiro uso, pelos preços do dia de cada conector, e dizer à Dani qual saiu mais barato por minuto. Não chutar valores.
