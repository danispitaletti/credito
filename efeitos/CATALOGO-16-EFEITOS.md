# Catálogo de 16 efeitos visuais — para as skills de edição da Dani

Fonte: anúncio da @ninja.automacoes, "16 efeitos de vídeo que o Claude cria" (visto em 19/12/2026). O vídeo vende um pacote de "195 animações". Aqui ficam só os efeitos, descritos para o Editor recriar com as ferramentas que já usa (ffmpeg, HyperFrames, motion em HTML/Remotion). Não depende de comprar o pacote.

Regras da Dani que valem para todo efeito: nada sobre o rosto, área segura do Instagram, sem laranja, roxo ou neon, destaques em dourado #D4AF37 ou terracota, fundo preto #0D0D0D. No máximo 1 efeito "forte" a cada 3–4 s, para não virar bagunça.

| # | Efeito | O que é (como aparece no vídeo) | Como fazer | Melhor uso no conteúdo da Dani | Skills onde encaixa |
|---|---|---|---|---|---|
| 01 | Parede de manchetes | Recortes de jornal e prints de notícia "colados" um sobre o outro ao redor da pessoa, entrando um a um com pancada | Prints reais da notícia (PNG), cada um entra com escala 120%→100% e leve rotação, sombra; 0,2 s entre um e outro | Abertura com notícia (estratégia Elias): "Pix", "Receita", "bloqueio" | Repórter, Sardinha, Tay |
| 02 | Zoom que atravessa | A câmera dá um zoom tão forte que "entra" na tela/objeto e sai na cena seguinte | Zoom 100%→400% em 0,4 s com motion blur, corte no pico, a cena nova começa já ampliada e volta a 100% | Transição de "o banco" para "a carteira" | Thiago, Tay, Vinci |
| 03 | Vertigem | Efeito "dolly zoom": a pessoa fica do mesmo tamanho e o fundo estica/encolhe | Recortar a pessoa (fundo separado), fundo escala 100%→130% enquanto a pessoa fica fixa; 1–1,5 s | Momento de choque: "sua conta foi bloqueada" | Thiago, Tay |
| 04 | Tela verde | A pessoa aparece na frente de outra cena (no vídeo, ao lado de alguém de macacão azul) | Remover o fundo do avatar (chroma/segmentação) e pôr sobre B-roll ou print | Dani "dentro" da notícia, da agência do banco, do posto | Sardinha, Repórter, Tay |
| 05 | Mockup de celular | Um celular com uma tela de app aparece flutuando ao lado da pessoa | PNG/vídeo da tela do app dentro de moldura de celular, entra deslizando de baixo com sombra | Mostrar a carteira, o Pix, o saldo em dólar digital | Escolinha, Thiago, Tay, Sardinha |
| 06 | Zoom digital | Moldura de câmera (cantos, "REC", tempo, zoom 1.15x / 1.29x) e punch-in no rosto | Overlay de visor de câmera (cantos brancos, ponto vermelho REC, contador) + punch-in 15–30% | Ênfase numa frase; simula 2ª câmera (ajuda no teste de ângulos) | Tay, Thiago, Vinci, todas |
| 07 | Recorte de papel | A pessoa vira um recorte com borda branca sobre papel/fundo colorido, com letras de revista ("RECORTE") | Recortar a pessoa, contorno branco 8–12 px, fundo de papel quadriculado/kraft, letras de bilhete de resgate | Bloco de "lista" ou "segredo"; é o DNA da Sardinha | Sardinha |
| 08 | Mundo de interface | Elementos de app (barra "editar meu reel", slider, cards) flutuando em volta da pessoa | Cards de interface em HTML/HyperFrames, entram em parallax, leve brilho | Falar de app, carteira, "passo a passo" | Escolinha, Thiago |
| 09 | Órbita | Cards/celulares girando em volta da pessoa, em 3D | 3–4 cards em órbita elíptica (perspectiva 3D), os de trás desfocados e menores | Mostrar várias opções: "3 carteiras", "4 redes" | Thiago, Diorama, Vinci |
| 10 | Quebra de moldura | A pessoa está dentro de um quadro (post de Instagram) e sai para fora dele | Pôr o vídeo dentro de moldura de post; a pessoa recortada passa por cima da borda | Gancho visual de entrada (diferente da poltrona!) | Tay, Thiago, Repórter |
| 11 | Rabisco tremido | Traços brancos e dourados desenhados à mão contornando a pessoa, tremendo | Linhas SVG animadas (stroke-dashoffset) + "boil" (tremor a cada 2–3 quadros) | Destacar a pessoa ou uma palavra; ar artesanal | Sardinha, Tay |
| 12 | Texto adesivo | Uma etiqueta (adesivo amarelo com o texto) que "cola" na tela com pancada e leve inclinação | Caixa arredondada com sombra, entra com escala 140%→100% e rotação −6°, som de "plop" | Palavra-chave: "Comenta CARTEIRA", "sem banco" | Tay, Repórter, Thiago, Escolinha |
| 13 | Antes e depois | Uma linha vertical passa pela tela e divide "antes" e "depois" | Duas versões do quadro e uma máscara que corre da esquerda para a direita, rótulos "antes"/"depois" | "Dinheiro no banco" × "dinheiro na carteira"; feed antigo × novo | Escolinha, Thiago, Tay |
| 14 | Recuo que revela | A câmera recua e mostra que a cena estava dentro de outra (no vídeo: a pessoa estava dentro da tela de um editor) | Zoom out 300%→100%: o vídeo vira uma janela dentro de um cenário maior (notebook, celular, outdoor) | Virada do vídeo (Elias): "e é aqui que entra o DeFi" | Thiago, Vinci, Tay |
| 15 | Profundidade (camadas) | Texto gigante passa POR TRÁS da pessoa e depois pela frente | Recortar a pessoa em uma camada; texto entre o fundo e a pessoa, com desfoque de movimento | Título forte: "PROFUNDIDADE", "SOBERANIA", número grande | Tay, Thiago, Vinci |
| 16 | Balão de comentário | Um comentário de Instagram (foto, @, texto) aparece como balão | Card de comentário estilo Instagram, entra com pop; usar comentário REAL (com permissão) ou genérico | "Caixinha", "vocês me perguntaram", prova social | Escolinha, Tay, post Twitter |

## Como aplicar sem exagerar
- Escolher **3 a 5 efeitos por vídeo**, não os 16.
- **Entrada**: 01, 04, 10 ou 14 ajudam a mudar o gancho visual de entrada (o feed não pode ficar igual).
- **Meio**: 05, 06, 08, 13 explicam.
- **Destaque**: 12, 15 e 11 marcam a palavra importante.
- **Virada/fim**: 14 ou 02 para a virada; 12 para o "Comenta CARTEIRA".
- Registrar no roteiro/EDL qual efeito entra em cada bloco.
