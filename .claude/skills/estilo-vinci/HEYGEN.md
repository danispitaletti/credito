# Produção pelo HeyGen — posições, cenários e ângulos

Quando o vídeo do estilo Vinci for gerado com o avatar da Dani no HeyGen (em vez de ela gravar), siga este guia.
Ele substitui a gravação: cada bloco do roteiro vira **um vídeo separado no HeyGen**, com a sua posição, e depois os blocos são emendados.

## Antes de gerar (confirmar com a Dani na hora)
1. **Avatar:** qual grupo de avatar dela usar (`list_avatar_groups` → `list_avatar_looks`). Nunca escolher um avatar ou look sem ela confirmar.
2. **Looks disponíveis:** anotar quais looks dela existem (cada um foi gravado num lugar/ângulo) e encaixar na tabela de posições abaixo. Se ela tiver menos looks que posições, repetir looks e diferenciar com zoom de corte (punch-in) na edição.
3. **Voz:** a mesma `voiceId` e o mesmo motor de voz em TODOS os blocos (senão a voz muda entre os itens). Rodar `get_video_voice_capabilities` uma vez e usar sempre a mesma linha.
4. **Custo:** dizer quantos blocos serão gerados (normalmente 7 a 8) antes de gerar. Um pedido pago por bloco; não repetir sem ela pedir.

## As posições (tirado do vídeo de referência)
A troca de posição avisa o público que começou um item novo. Gancho e fechamento usam a MESMA posição (passa confiança e fecha o vídeo como abriu).

| Bloco | Posição A/B/C | Enquadramento | Gesto (motionPrompt) | Na edição |
|---|---|---|---|---|
| **Gancho** (0–5 s) | **A** — sala ampla e clara, fundo desfocado com luzes, sentada | Plano médio (da cintura para cima), de frente | "fala com energia, mão aberta mostrando 5 dedos ao dizer o número de itens, gesto de 'vem cá' no final" | Cabeçalho "PARTE 1 / tema". Punch-in no fim do gancho |
| **Item 1** | **A** (mesma do gancho) | Plano médio | "gestos abertos e explicativos, mão no peito ao falar 'você'" | 1º rajada de B-roll no meio; punch-in em 1 gesto |
| **Item 2** | **B** — outro canto, fundo de madeira/escritório | **Mais perto, de lado (3/4)**, rosto e ombros | "mostra 2 dedos ao dizer o número do item, depois fala próxima e calma" | Título "2º …" |
| **Item 3** | **C** — estante de madeira atrás, outra sala | **Mais aberto**, corpo inteiro na poltrona | "abre os braços ao dizer o título, depois aponta para a câmera" | Título "3º …" |
| **Item 4** | **A** ou **B** | **Close de frente** (rosto) | "mão aberta com 4 dedos ao começar, tom sério" | Título "4º …" |
| **Item 5** | **C** | Plano médio | "dedo indicador para cima, tom de alerta" | Título "5º …" (ponte para a oferta) |
| **Oferta** | **A** (volta ao gancho) | Plano médio, de frente | "calma e confiante, mãos juntas, poucos gestos" | **Sem B-roll**, só o rosto |
| **CTA** | **A** | Plano médio → punch-in leve | "aponta para baixo (comentários) ao dizer 'comenta'" | Legenda com a palavra-chave em destaque |

Se a Dani só tiver 1 look: gere tudo nele e crie as posições na edição com zoom de corte — **A** = sem zoom, **B** = zoom 1,3× deslocado para um lado, **C** = sem zoom + B-roll mais longo na entrada do item. Fica pior que looks diferentes; avise ela.

## Regras para o HeyGen
- **Um bloco = um vídeo** (`create_video_from_avatar`, 9:16, 1080p). Título no HeyGen: "Vinci – <tema> – bloco 0N".
- **Script do bloco:** o texto exato do roteiro dela, sem reescrever. Frases curtas; vírgula e ponto dão as pausas.
- **Fundo:** usar o fundo do próprio look. Só trocar o fundo por imagem se o look aceitar recorte (matting) e a Dani pedir — fundo trocado costuma parecer falso.
- **Gestos:** `motionPrompt` da tabela. O HeyGen **não garante** dedos contando; conferir os frames. Se o gesto não sair, o número entra só como título na tela (já está no plano).
- **Sem legenda do HeyGen** (a legenda é feita na montagem, no estilo Vinci).
- Acompanhar cada vídeo com `get_video` até ficar pronto; baixar os arquivos para a pasta de trabalho.

## Depois de gerar
1. Emendar: `python3 scripts/vinci.py juntar $W/bruto.mp4 $W/bloco01.mp4 $W/bloco02.mp4 …` (na ordem do roteiro).
2. Seguir o passo a passo do `SKILL.md` a partir do passo 1 (transcrever). No passo 2, normalmente só é preciso cortar o silêncio do começo e do fim de cada bloco.
3. Na conferência final, olhar também: boca sincronizada com a fala, mãos sem deformação, transição entre blocos sem pulo de voz ou de volume.

## Ficha para preencher amanhã (copiar para a pasta de trabalho)
```
TEMA: 
PALAVRA DO CTA: 
AVATAR (grupo): 
LOOK A (sala clara, plano médio): 
LOOK B (lado/3-4, madeira): 
LOOK C (estante, aberto): 
VOZ (voiceId + motor): 
BLOCOS: gancho | item1 | item2 | item3 | item4 | item5 | oferta | cta
```
