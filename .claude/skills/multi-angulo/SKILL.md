---
name: multi-angulo
description: MULTI-ÂNGULO — transforma UM take gravado com câmera parada (vídeo cru da Dani @dani.defibit ou clipe do avatar HeyGen) em vários ângulos de câmera do MESMO momento (lateral, de cima, close fechado no rosto, plano aberto), mais troca de luz (dia/noite, quente, frio) e troca de cenário com a roupa acompanhando. Os gestos, a boca e o áudio continuam iguais, então os ângulos cortam em sincronia. Método do anúncio da Kairogen "O futuro do conteúdo": Claude + Kairogen, modelo Kling Video O1 Edit. Use quando a Dani disser "vários ângulos", "multi-ângulo", "multiangulo", "muda o ângulo da câmera", "faz parecer que tem várias câmeras", "troca a luz do vídeo", "vira noite", "me coloca em outro cenário" ou pedir a edição "igual ao vídeo dos ângulos".
---

# Multi-ângulo — uma câmera, vários ângulos

Referência: anúncio da Kairogen "O FUTURO DO CONTEÚDO" (61 s), que a Dani mandou em 20/12/2026.
Um homem grava sentado numa poltrona, com uma câmera parada. A IA devolve o mesmo take visto de outros lugares.

## O que a técnica faz (o que o vídeo mostra)
1. **Ângulos novos do mesmo take:** lateral 3/4, por trás do ombro, de cima (plongée), close bem fechado nos olhos e na boca, detalhe da mão. O gesto da mão continua exatamente igual.
2. **Luz:** dia vira noite; luz quente atrás; clima frio e azul. Dá para errar e voltar ("tá azul demais").
3. **Cenário inteiro:** sai da sala e aparece numa montanha com neve. A roupa vira jaqueta de esqui e a touca acompanha. Os objetos da mão também mudam junto.
4. **Resultado:** "grava uma vez e sai com dez vídeos diferentes para testar no mesmo dia".

## Ferramenta
- **Kairogen → modelo `kling-video-o1-edit-image-to-video` (Kling Video O1 Edit).**
  - Entra 1 vídeo de origem e até 4 imagens de referência (opcional). O prompt é obrigatório.
  - Use `keep_original_sound: true`: o áudio original fica, então todo ângulo casa com a mesma voz.
  - Precisa de plano pro ou maior. A Dani tem o plano **pro** desde 10/12/2026.
- Não é text_to_video e não é KairoClone. Aqui o take é o mesmo e só a câmera, a luz ou o cenário mudam.
- **Fonte do take** (a Dani não grava, salvo na grava-e-arruma):
  - (a) um clipe do avatar HeyGen já pronto, a fonte mais comum;
  - (b) um vídeo cru dela com o celular parado;
  - (c) a saída da skill grava-e-arruma.
  Câmera parada, plano médio e corpo inteiro no quadro dão o melhor resultado.

## Passo a passo
1. **Escolher os trechos.** Cortar o take em pedaços curtos, um por bloco do roteiro (cerca de 5–10 s cada; o limite exato do modelo vem no orçamento). Usar os blocos 🟡/🔵/🔴 da regra de tom do editor.
2. **Plano de ângulos.** Para cada trecho, escolher 1 ângulo (tabela abaixo). Nunca o mesmo ângulo duas vezes seguidas. Um close fechado em cada troca de tom.
3. **Subir o trecho** na Kairogen (request_reference_upload ou o widget de upload).
4. **Orçamento primeiro:** `estimate_cost` com o mesmo vídeo e os mesmos parâmetros. Mostrar à Dani o custo em créditos de TODOS os trechos somados. Gerar só depois do "sim" dela.
5. **Gerar** com `generate_video`, passando o `expected_credits` do orçamento. Um trecho por chamada. Não repetir chamada paga sozinho depois de falha.
6. **Montar** com ffmpeg:
   - todos os trechos gerados voltam na ordem certa sobre o MESMO áudio original;
   - alternar o original com os ângulos novos;
   - cortar no começo de frase ou no gesto, nunca no meio da palavra;
   - conferir a sincronia da boca em cada corte. Se um ângulo dessincronizar, usar o original naquele trecho.
7. **Entregar** a prévia leve à Dani antes de qualquer fila de publicação. Quem publica é a fila do Agente 01 · Diretor.

## Prompts (em inglês, que o modelo entende melhor; mudar só o que muda)
| Efeito | Prompt base |
|---|---|
| Lateral 3/4 | `Same scene and same take, re-filmed from a 45-degree side angle on the left, medium shot. Keep the person, gestures, lip movement and timing identical.` |
| Por trás do ombro | `Same take re-filmed from behind her right shoulder, over-the-shoulder shot, her face partly visible. Identical gestures and timing.` |
| De cima | `Same take re-filmed from a high angle above, looking down at her, wide shot. Identical gestures and timing.` |
| Close fechado | `Same take, extreme close-up on her eyes and mouth, shallow depth of field. Identical lip movement and timing.` |
| Detalhe da mão | `Same take, close-up on her hands while she gestures. Identical motion.` |
| Noite | `Same scene and take, now at night, dark room lit by warm practical lamps. Identical gestures and timing.` |
| Luz quente | `Same scene and take, warm orange light behind her, golden hour mood.` |
| Clima frio | `Same scene and take, cool blue color grade, soft cold light.` |
| Cenário novo | `Same take, she is now outdoors on a snowy mountain top above the clouds; her outfit becomes a winter jacket that fits the scene; objects in her hands change to match. Identical gestures, lip movement and timing.` |

Para a Dani, trocar a montanha por cenários DeFi: escritório de vidro à noite com a cidade, varanda com vista de praia, mesa com notebook e gráficos, rua de comércio (para o tema comerciantes).
Para manter o rosto e a roupa fiéis, usar até 4 imagens de referência, que são fotos dela ou do look aprovado.

## Como usar no Reel da Dani
- **Gancho visual de entrada (regra 3b do cardápio):** começar com um ângulo que o feed nunca teve (de cima, por trás do ombro ou close extremo) em vez do avatar centralizado de frente.
- **Teste de ângulos já pedido** ("vamos testar em 2 vídeos"): esta skill é a forma de fazer, com pelo menos 3 ângulos por vídeo, mais o close em cada troca de tom.
- **Formato "antes e depois"** (efeito 13 do catálogo): tela dividida com ORIGINAL embaixo e VÍDEO DE IA em cima, igual ao anúncio. Serve para um Reel que mostra a técnica.
- **Combina com qualquer skill de edição** (Tay, Thiago, Sardinha, Escolinha, Vinci, Elias). Esta skill gera o bruto com ângulos; a skill de edição põe legenda, B-roll e efeitos por cima.

## Cuidados
- Marcar o post como conteúdo de IA no Metricool (isAiGenerated / isAiGeneratedContent / isAigc).
- Não colocar efeito por cima do rosto no close.
- Custo: cada trecho é cobrado à parte. Somar tudo e confirmar antes de gerar. O preço sai do `estimate_cost` com o vídeo de verdade.
- Não prometer "sem custo": a Kairogen cobra créditos por trecho.
