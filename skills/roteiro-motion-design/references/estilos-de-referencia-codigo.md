# Estilos de referência em código — sete dialetos novos (9 a 15) vistos em 17 vídeos

Complementa `estilos-de-referencia.md` (dialetos 1 a 8). Aqui estão vídeos **feitos inteiramente em código** (Remotion, Three.js, GLSL, Canvas), recebidos já pré-classificados por uso (YouTube, educativos, Reels, especiais, notícias, história). A classificação foi mantida e aprofundada: cada vídeo ganhou ficha, os vídeos foram agrupados em dialetos e cada dialeto diz para que serve no Club Martech. **Regra que não muda:** a identidade visual da marca (spec de vídeo do guia de marca) é sagrada; o dialeto muda composição, ritmo e estrutura, nunca cor de marca nem fonte.

## Como foi lido (e o que não foi visto)

Fonte: páginas públicas em skillry.dev/ai-videos/opus-5-5 (vídeo original, técnica declarada e prompt quando o autor publicou). Medido: duração, proporção, **cortes duros** por detecção de cena (limiar 0,32) e 12 a 16 quadros por vídeo. **Não ouvi o áudio**; o que se diz de som vem do prompt publicado. Movimento entre quadros foi inferido da sequência. São obras de terceiros: estudamos **linguagem**, nunca copiamos peça, logo, personagem, trilha ou texto.

Leitura importante dos números: **cortes duros baixos não significam vídeo parado.** Daniel Haida, Howdevelop, 0xrapzz, Manuelogomigo e Waseemkhalo têm zero corte detectado e muito movimento: são **planos-sequência**, em que a cena seguinte nasce de um objeto da anterior. Prasenx (28 cortes em 15 s) e Zheke (26 em 15 s) são o oposto: corte no tempo da batida.

## Fichas dos 17 vídeos

| Vídeo | Duração · formato · cortes | Técnica declarada | O que é | Assinatura que vale estudar |
| --- | --- | --- | --- | --- |
| geneLab_999 (`genelab-999-088672`) | 15 s · 16:9 · 8 | Remotion, Canvas, SVG; trilha gerada em código | showreel de "princípios de motion" | **moldura de HUD** (timecode, "03/07", cantos de registro, "1920×1080 · 30 fps · 120 BPM"); cada capítulo é um princípio com rótulo técnico ("TRIM PATHS", "SQUASH & STRETCH"); fundo troca de cor por capítulo (preto, creme, laranja, azul); fecha em painel de dados e marca |
| prasenx (`prasenx-693512`) | 15 s · 16:9 · 28 | GLSL, Canvas, Web Audio; "cada corte cai na batida" | showreel tipográfico | **uma palavra por corte** em tipografia condensada gigante ("EVERY / CUT. / BEAT."); curva de easing desenhada como abertura; texto com textura de shader; grade isométrica de cubos; brilho tipo neon; 1,9 corte por segundo |
| mousszy-baby (`mousszy-baby-014197`) | 15 s · 16:9 · 9 | Canvas | showreel de agência | **frase em duas cartelas** ("On ne fait pas que des vidéos" → "On fait bouger les idées"), grade de formas coloridas, **faixas de texto diagonais em loop**, letras da marca em blocos coloridos tipo película |
| zheke (`zheke-622583`) | 15 s · 1:1 · 26 | GLSL, WebGL, partículas | showreel quadrado | **"I CAN ___"** fixo em cima e verbo gigante embaixo que **faz o que diz** (SQUASH amassa, STRETCH estica, BEND LIGHT refrata, GO entra em túnel); risco laranja sobre "AFTER EFFECTS"; ponto laranja como assinatura |
| astrodevil (`astrodevil-392708`) | 15 s · 16:9 · 11 | Canvas, SVG, GSAP | vídeo de credenciais de estúdio | começa num **terminal** (`npx … launch`), cartelas de **número gigante** ("12,000+", "260K+", "33+") com legenda fina e micrográfico; palavras-capítulo em tela cheia (TUTORIALS, COMMUNITY); paleta preto + laranja quente |
| manuelogomigo (`manuelogomigo-052364`) | 15 s · 16:9 · 0 | Canvas, SVG | filme de produto (hospedagem de vídeo) | **objeto de pontos** (meio-tom) que vira arquivo, barra de upload, plano inclinado, **globo de pontos com arcos** ("Delivered everywhere · 200+"), símbolo do infinito em partículas; serifa elegante + laranja; claro e escuro alternados; plano-sequência |
| madhav-xo (`madhav-xo-524440`) | 10 s · 16:9 · 2 | Three.js, GLSL | apresentação pessoal técnica | terminal compilando → **nuvem de partículas** → **camadas isométricas em wireframe com nós brilhantes** ("FULL-STACK") → **cadeado de partículas** → chaveamento de torneio luminoso → nome cromado; ciano sobre azul-noite |
| tomandrieu96707 (`tomandrieu96707-875264`) | 52 s · 16:9 · 3 | Canvas, SVG, GSAP | história da empresa ("quem somos") | **colagem de caderno**: papel pautado, fita adesiva, fotos recortadas com contorno branco, **ano em etiqueta amarela**, mapa desenhado à mão, contador manuscrito ("22.305 spots"), legenda em faixa de papel |
| daniel_haida (`daniel-haida-636937`) | 14 s · 16:9 · 0 | Remotion; trilha sintetizada em Python | filme de produto "nível Apple" | **interface recriada em profundidade**: câmera virtual desliza sobre o dashboard, desfoque de profundidade, recibo de papel entra em cena, anel de pontuação; uma frase curta por plano ("Alles im Blick"); escuro + dourado; plano-sequência |
| aschapmann (`aschapmann-724497`) | 30 s · 16:9 · 1 | Remotion | lançamento de SaaS | **arco problema → produto → valor**: mural de posts ao fundo, título com palavra de cor, **três cartões de problema lado a lado**, barco da marca em mar de linhas, cartões de prova em linha do tempo ("Day 1 → Week 2+ → Month 3+") |
| eyadnour (`eyadnour-172216`) | 106 s · 16:9 · 2 | Three.js, Canvas, Web Audio | **explicador interativo** de como o QR code guarda e repara a mensagem | **um objeto o vídeo inteiro** (o QR); câmera inclina para isométrico; **camadas coloridas mostram partes** (dados em laranja, redundância em azul); dano medido ("19% · still reads"); **história encaixada** ("1994 · Masahiro Hara"); termina convidando a quebrar o código |
| howdevelop (`howdevelop-733090`) | 30 s · 16:9 · 0 | — | lançamento de ferramenta para devs | **linha tracejada contínua** que atravessa o filme e carrega cada cena (`chat()` → onda de áudio → película → agentes → MCP); halo colorido difuso ao fundo; frases de duas linhas; plano-sequência |
| 0xrapzz (`0xrapzz-433554`) | 45 s · 16:9 · 0 | Remotion, Canvas, SVG, GSAP | demonstração de motion | **seções numeradas** ("01 — KINETIC TYPE", "04 — DATA IN MOTION"); frase que se escreve e ganha marca-texto; grade de formas atravessada por curva; **gráfico de barras que cresce com rótulo de variação** ("+63%"); assinatura minúscula |
| nehalmax (`nehalmax-802479`) | 32 s · 16:9 · 1 | Canvas, SVG, GSAP, CSS | teaser de plataforma educacional | frase de dor → **editor de código e console** clicados por cursor → telas do produto em **carrossel 3D** → mascote; violeta escuro + rosa |
| rehan-shei (`rehan-shei-839416`) | 30 s · 16:9 · 16 | Canvas, pixel art | trailer de jogo | **HUD de jogo** completo (barra de vida, nível, mapa), golpe nomeado em letreiro pixel ("WORLDREAVER"), chefe com barra própria; cartão final "play free" |
| waseemkhalo (`waseemkhalo-636267`) | 29 s · 9:16 · 0 | Canvas, pixel art | anúncio vertical de jogo | **frase de efeito em duas batidas** ("Fork around." / "Find out."), personagem pixel grande no gancho, HUD discreto, CTA em botão largo; plano-sequência vertical |
| majidmanzarpour (`majidmanzarpour-927543`) | 11 s · ~6:5 · 0 | Canvas 2D, 128×96 escalado | animação em loop | **resolução lógica fixa e paleta de ~24 cores**, sem antisserrilhado; mago conjura em ciclo; mostra que restrição técnica vira estilo |

## Os sete dialetos novos

### 9. Showreel com moldura de HUD (`hud-showreel`)
**Vistos em:** geneLab_999, prasenx, zheke, mousszy-baby (e o fechamento de astrodevil).
- **O que define:** o quadro vira "tela de estúdio": timecode, contador de capítulo ("03 / 07"), especificação técnica no rodapé, cantos de registro. Cada capítulo demonstra **uma ideia com o próprio movimento** (a palavra faz o que diz). Fundo troca de cor chapada por capítulo; tipografia condensada gigante; corte na batida.
- **Ritmo medido:** 0,5 a 1,9 corte duro por segundo; capítulos de 1,5 a 2,5 s.
- **Para o Club Martech:** a moldura de HUD em Work Sans fina e violeta claro serve de **assinatura da série** "Como funciona" (capítulo, camada atual, tempo). "A palavra faz o que diz" é o melhor recurso para Reels de conceito ("CACHE" que se repete pronto, "PROPAGAÇÃO" riscada). Troca de fundo: só preto e branco com violeta (regra do frame); laranja, azul e creme das referências ficam de fora.

### 10. Filme de produto em profundidade (`produto-profundidade`)
**Vistos em:** daniel_haida, aschapmann, astrodevil, nehalmax.
- **O que define:** a interface é recriada e filmada por uma **câmera virtual** que desliza, inclina e muda o foco; profundidade de campo; um número grande ou uma frase curta por plano; halo da cor da marca ao fundo; arco problema → produto → prova.
- **Ritmo medido:** quase sem corte (0 a 1 em 14 a 30 s): o movimento de câmera faz a montagem.
- **Para o Club Martech:** mostrar **ferramentas web do Club, painéis e relatórios** (GA4, UTM, CRM) como se a câmera passeasse pela tela. Exige o asset real da interface; texto inventado em tela recriada é proibido. Os três cartões de problema lado a lado (aschapmann) viram o capítulo "onde quebra".

### 11. Infraestrutura em partículas (`infra-particulas`)
**Vistos em:** madhav-xo, manuelogomigo, howdevelop.
- **O que define:** sistemas técnicos desenhados com **pontos, linhas e brilho**: terminal que compila, nuvem de partículas, camadas isométricas em wireframe com nós acesos, cadeado de partículas, **globo de pontos com arcos**, linha tracejada contínua que leva de uma cena à outra. Escuro, uma cor de luz, título cromado ou limpo.
- **Para o Club Martech:** é o dialeto natural da série "Como funciona" (DNS, e-mail, TLS, CDN, IA). Violeta e menta no lugar do ciano; o **globo de meio-tom** substitui globo de wireframe; a **linha contínua** de howdevelop amarra o pedido que atravessa o vídeo inteiro.

### 12. Explicador de objeto único (`objeto-explicado`)
**Visto em:** eyadnour (QR code, 106 s).
- **O que define:** um único objeto é o palco do começo ao fim; a câmera gira, inclina e entra nele; **camadas de cor revelam as partes** (dado, redundância, marcador); números medem o efeito ("19% de dano · ainda lê"); um parágrafo de história entra no meio ("1994, quem inventou"); termina com convite à ação.
- **Ritmo:** lento e longo, 2 cortes em 106 s; som desenhado.
- **Para o Club Martech:** modelo para explicadores longos do YouTube e aulas abertas: o pacote de rede, o e-mail com cabeçalhos, o token de IA. É a evolução do método 3Blue1Brown (palco contínuo) com estética de produto.

### 13. Dados em movimento editorial (`dados-editorial`)
**Vistos em:** 0xrapzz, astrodevil.
- **O que define:** seções numeradas com rótulo técnico, frase que se escreve e recebe marca-texto, **gráfico de barras que cresce e ganha rótulo de variação**, número gigante com legenda fina e micrográfico.
- **Para o Club Martech:** notícias com dado, relatórios e "número da semana". Todo número com fonte ou "exemplo ilustrativo" na tela (regra 10 do roteiro).

### 14. Colagem de caderno (`colagem-caderno`)
**Visto em:** tomandrieu96707.
- **O que define:** papel pautado, fita adesiva, fotos recortadas com contorno, **ano em etiqueta amarela**, mapa desenhado à mão, números manuscritos, legenda em faixa de papel; câmera passeia sobre a mesa.
- **Para o Club Martech:** **história de empresas e de pessoas** (categoria História), linha do tempo de mercado e bastidores. Conversa com as capas em colagem do blog. Fotos de pessoas reais só com fonte e direito de uso; rosto de pessoa real gerado por IA só com autorização dela.

### 15. Pixel art de jogo (`pixel-jogo`)
**Vistos em:** rehan-shei, waseemkhalo, majidmanzarpour.
- **O que define:** resolução lógica baixa e fixa, paleta curta, HUD de jogo (vida, nível, barra de progresso), golpes nomeados em letreiro, frases de efeito em duas batidas.
- **Para o Club Martech:** especiais leves, história contada como "fase de jogo" (o funil como fases, o chefe final é o churn), séries para comunidade. Pixel art com sprites bem-acabados, não esboço.

## Pré-classificação × leitura aprofundada

| Uso | Pré-classificação | Leitura aprofundada (dialeto que domina) | Observação |
| --- | --- | --- | --- |
| YouTube | genelab, prasenx, mousszy, zheke, astrodevil, manuelogomigo, madhav, tomandrieu | 11 `infra-particulas` e 12 `objeto-explicado` para o corpo; 9 `hud-showreel` para abertura e capítulos; 14 para episódios de história | showreels de 15 s servem como **vinheta e capítulo**, não como corpo de vídeo longo |
| Educativos | genelab, daniel_haida, tomandrieu, aschapmann, eyadnour, manuelogomigo, zheke, howdevelop, prasenx, madhav, mousszy | 12 `objeto-explicado` como espinha; 11 para sistemas; 10 para ferramenta real; 9 para reforçar um conceito numa batida | eyadnour é a referência mais próxima do que a série precisa |
| Reels | genelab, 0xrapzz, howdevelop, zheke, astrodevil, prasenx | 9 `hud-showreel` ("a palavra faz o que diz") e 13 com um número | zheke é quadrado: recompor para 9:16, não esticar |
| Especiais | 0xrapzz, prasenx, manuelogomigo, howdevelop, genelab, mousszy | 9 + 11 misturados (abertura de evento, lançamento, retrospectiva) | — |
| Notícias | prasenx, astrodevil, zheke, tomandrieu, nehalmax, howdevelop | 13 `dados-editorial` com 10 quando houver interface oficial | notícia segue a regra de fonte aberta e link oficial; nada de UI inventada |
| História | rehan-shei, astrodevil, waseemkhalo, majidmanzarpour, tomandrieu, manuelogomigo, zheke | 14 `colagem-caderno` como base; 15 `pixel-jogo` para histórias contadas como jornada | astrodevil e zheke entram como recurso de capítulo (número gigante, palavra-verbo) |

## Padrões que se repetem (≥ 3 vídeos)

| Padrão | Onde | Como usar |
| --- | --- | --- |
| **Plano-sequência:** a cena seguinte nasce de um objeto da anterior | daniel_haida, howdevelop, 0xrapzz, manuelogomigo, waseemkhalo, eyadnour | transição por objeto em vez de corte; corte duro só na batida ou no clímax |
| **Moldura de HUD** (timecode, capítulo "N / total", cantos) | genelab, madhav, 0xrapzz, astrodevil | assinatura de série; mostra a camada atual e o capítulo |
| **A palavra faz o que diz** | zheke, prasenx, mousszy | Reels de conceito; uma palavra por batida |
| **Número gigante + legenda fina + micrográfico** | astrodevil, 0xrapzz, manuelogomigo, eyadnour | um número por cartela, com fonte |
| **Terminal ou cursor como gancho** | astrodevil, madhav, nehalmax | abrir explicador técnico com comando ou clique real |
| **Halo difuso da cor da marca ao fundo** | howdevelop, daniel_haida, aschapmann, nehalmax | dá profundidade sem textura; violeta escuro |
| **Assinatura final mínima** (nome + frase + endereço) | todos os showreels | nosso cartão final já segue |

## Como escolher (amplia a tabela de `estilos-de-referencia.md`)

| O vídeo é… | Dialeto |
| --- | --- |
| explicar como um sistema técnico funciona (rede, e-mail, IA) | 11 `infra-particulas`, com 12 `objeto-explicado` se for longo |
| explicador longo de um objeto só | 12 `objeto-explicado` |
| Reel de conceito ou abertura de série | 9 `hud-showreel` |
| mostrar ferramenta, painel ou relatório real | 10 `produto-profundidade` |
| notícia ou relatório com número | 13 `dados-editorial` |
| história de empresa, pessoa ou mercado | 14 `colagem-caderno` (ou 15 `pixel-jogo` em tom leve) |

Misturar é esperado: um dialeto domina, outro entra como capítulo ou vinheta. Registre a mistura no plano do vídeo.
