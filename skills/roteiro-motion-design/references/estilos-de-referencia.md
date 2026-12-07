# Estilos de referência — oito dialetos extraídos de 19 vídeos

Abra ao escolher **o jeito** de um vídeo antes de escrever a direção de arte. **Vídeos feitos em código** (Remotion, Three.js, GLSL: showreel com HUD, infraestrutura em partículas, explicador de objeto único, colagem de caderno, pixel art) estão nos dialetos 9 a 15 de [estilos-de-referencia-codigo.md](estilos-de-referencia-codigo.md). Cada dialeto é uma família de estilo observada em vídeos de referência; a coluna "Para o Club Martech" diz como traduzir para a marca (violeta, preto, Work Sans, voz de desafiante) sem copiar nada. **Regra:** a identidade visual da marca (spec de vídeo do guia de marca) é sagrada; o dialeto muda composição, ritmo e estrutura, nunca cor de marca nem fonte.

## Como foi lido (e o que NÃO foi visto)

Análise de 19 vídeos, feita com o script de análise de referência da skill `producao-de-video`: título, canal, duração, descrição pública e um **mosaico de 1 quadro por segundo** (~160 px cada). **Não vi:** áudio e música, a fala (a legenda pública veio vazia), resolução real, nem o movimento entre quadros — transições e ritmo foram **inferidos** da sequência. Serve para paleta, composição, tipografia, estrutura de atos e cadência de cenas; não serve para som nem sincronia fina. O que está em "aprendi" é leitura de imagem, não fato medido. São obras de terceiros: **estilo (ideias), nunca peça, logo, imagem ou trecho.**

## Os oito dialetos

### 1. Filme de produto por prompt (`prompt-ui`)
**Vistos em:** Base44 "Your ideas, your apps" (`oIcP3BOvyeY`, 56 s), Anthropic "Introducing Cowork" (`UAmKyyZ-b9E`, 69 s), OpenAI "Astra for Law" (`YeeGHCixr7o`, 78 s).
- **Visual:** fundo claro quase vazio (creme, bege, branco), texto pequeno e centrado, **interface recriada em cartões planos** com sombra suave e muita margem. Cada marca muda só o tempero: serifa e faísca terracota (Anthropic); neutro puro com **uma palavra colorida** por frase (OpenAI); gradientes quentes pêssego/lilás e telas de apps em estéticas diferentes (Base44).
- **Dispositivo central:** uma **barra de prompt** com texto sendo digitado e um **cursor** que clica; a tela responde. Lista de passos com marcas de feito, balões, painel de artefatos.
- **Ritmo:** lento, uma ideia por tela, texto que se escreve palavra a palavra, vários segundos de respiro; fecha em **cartão simples com logo e uma frase** que segura longo.
- **Para o Club Martech:** inverter para fundo preto com violeta. Serve para mostrar **o método** (ferramentas ligando-se, um prompt virando sistema) e o produto "formação" sem exagero. Cuidado: recriar interface exige o asset real (regra: texto dentro de tela recriada precisa existir no produto).

### 2. Manifesto em imagem real com cartelas de texto (`manifesto-real`)
**Visto em:** Base44 "Can't is Dead" (`kkKpOvcQJEE`, 45 s).
- **Visual:** montagem de **pessoas reais fazendo** (cozinha, escritório, rua), planos rápidos de mão, luz natural, intercalada com **blocos de tipografia grotesca enorme** em fundo off-white ("Builders", "It's a mindset"), grade de rostos tipo polaroid, telas de produto dentro de dispositivos; **bumper em cor chapada** com logo branco no início/fim.
- **Ritmo:** corte curto, uma frase de manifesto por cartela, fecha em cor da marca.
- **Para o Club Martech:** cartelas em Work Sans pesada sobre preto; bumper violeta chapado. **Rostos de alunos só com autorização escrita**; gerar gente por IA para fazer papel de aluno é proibido.

### 3. Apresentador + tipografia grande + UI flutuando (`apresentador-colagem`)
**Visto em:** Base44 "Build the app you have in mind" (`OCVnyeFoT3w`, 58 s).
- **Visual:** apresentadora em plano médio, cortes para **linhas de texto enormes que entram escalonadas** com um retrato pequeno encaixado entre as linhas; **telas de app e fotos como recortes soltos** sobre bege, com sombras, adesivos e **marcas de registro** nos cantos; logos de integração que "pipocam"; mascote laranja como acento; bumper em azul-royal chapado no início e no fim.
- **Para o Club Martech:** é o dialeto mais próximo do que já fazemos (webcam + legenda + cartões). Ganhos a copiar: **texto grande que entra em linhas com o retrato do orador entre elas**, marcas de registro finas nos cantos, recortes soltos em vez de painéis alinhados.

### 4. Luz cósmica de fonte única (`luz-cosmica`)
**Vistos em:** seven "concept quasar" (`vchl8L85MVc`, 45 s), "EVER PURPLE" (`0F1oS_1kyg0`, 56 s), "Journey" (`78wDswmBDtU`, 38 s); Ordinary Folk "Minima: Manifesto" (`NjRaUNfcs-E`, 1:38).
- **Visual:** fundo preto/azul-marinho; **um elemento luminoso por vez** (ponto, anel, esfera, "sol") cercado por **rastros de luz em órbita desenhados como traço** (curvas que se desenham e se fecham), duotom em degradê (rosa-violeta, pêssego-verde-água), grão discreto. Nos filmes ilustrados (Minima) a luz laranja-branca sobre azul profundo guia a história inteira, com silhuetas e mãos pintadas.
- **Estrutura recorrente:** **começa num pontinho** e cresce (do micro ao macro), uma forma **vira a próxima** (anel → hélice → galáxia), clímax claro e saturado, e **o título só aparece no fim**, pequeno e centrado, sobre branco ou preto.
- **Para o Club Martech:** o violeta casa de graça. Ótimo para **abertura/vinheta** e para a virada "de executor para operador de sistema" (ponto → rede → hub). Cuidado com brilho: o clímax claro conta como troca preto↔branco (≤ 3 por segundo, um clarão por cena).

### 5. Objeto monocromático que se transforma (`objeto-monocromatico`)
**Visto em:** seven "Comma" (`Q_ROGVLc4TA`, 25 s; ~1 milhão de visualizações) e, em parte, "motiongraphic practice" (`5cp1b8PX1RQ`, 30 s).
- **Visual:** estúdio cinza-claro quase branco, **um objeto por vez, centrado**, com sombra suave (cubo, disco, xícara, losango, teclado), um **ponto preto** como motivo recorrente, e corte para preto no fim. O próprio autor diz que o foco foi **quanto detalhe pôr e quanto simplificar**, não animação vistosa.
- **Estrutura:** **cadeia de formas** (cada objeto nasce do anterior por correspondência de forma/posição).
- **Para o Club Martech:** conceito em fundo preto com objetos brancos e um acento violeta; ideal para **explicar uma ideia abstrata em 15–25 s** (silo → conexão → sistema). Restrição é a técnica.

### 6. Tipografia cinética por frase, em cenas (`tipografia-cena`)
**Vistos em:** seven "BLACKPINK – Pink Venom" kinetic typography FMV (`XDo83PnT-Sk`, 26 s, 24 fps, 4 dias de trabalho) e "hello seven" (`pb0TQo-G4BE`, 42 s).
- **Visual:** título manuscrito em neon rosa sobre preto-azulado com **feixes de luz** saindo de uma fresta; depois **cada palavra ou verso ganha a sua cena tipográfica**, alternando **fundo escuro, branco e campo de cor cheio** (rosa em degradê), cada uma com tratamento próprio (a palavra "waving" ondula; "KICK IN" chuta uma porta; "POP" estoura). Em "hello seven", cartelas minúsculas sobre preto separam trechos de ilustração chapada em cores saturadas.
- **Para o Club Martech:** **uma frase = uma cena** serve direto a Reels narrados. Alternar preto, branco e violeta chapado — **respeitando ≤ 3 trocas claro/escuro por segundo**. O tratamento de cada palavra deve vir do **significado** (ver regra 2 do roteiro: movimento complementa, não ilustra).

### 7. Jornada contínua de câmera, escuro → claro (`jornada-continua`)
**Vistos em:** Ordinary Folk "Webflow – Welcome to the Age of No-code" (`_qCBg_Wsr8M`, 1:30) e "Minima: Manifesto" (`NjRaUNfcs-E`).
- **Visual:** uma **câmera que atravessa o mundo** sem corte aparente (zoom que passa por dentro de uma forma e sai em outra cena). No Webflow: **blueprint escuro** (grade, wireframes de interface se montando) → esferas brilhantes → **degradês pastel lavanda/azul/coral** → planetas → cartão creme com logo pequeno. Progressão **do escuro e técnico ao claro e aberto**, que é a própria mensagem.
- **Para o Club Martech:** a paleta índigo/violeta é irmã da nossa. Serve para **manifesto/abertura de evento** (60–90 s). Caro de produzir à mão; em HyperFrames, faça com 3–4 cenas ligadas por zoom-through (`hyperframes`, `references/motion.md`; conferência com `npx hyperframes keyframes`) em vez de 12.

### 8. Processo de quem faz motion (`processo-de-estudio`)
**Vistos em:** The Video Shop "4 Tips for Generating Ideas in Motion Design" (`MKPyHfRVHaU`, 9:45), Jordan Taylor Wright "Can You Build a Full Scene From References?" (`6239-MK5D9k`, 3:32), Magnific "Using Reference Video to Control Movement" (`JdGqb5chXTk`, 2:33).
- **O que aparece na tela da aula de ideias:** cartelas "TIP 02 — SKETCH", "TIP 03 — LET IT BREW", "BONUS — DESIGN FIRST, ANIMATE SECOND", "NEVER ANIMATE A BAD DESIGN" e um quadro "mindmap · sketches · image ref · footage · moodboard" (a dica 1 parece tratar de reunir referência; a dica 4 não ficou legível — não afirmo qual é). Estética de cartela: condensada pesada, vermelho e amarelo sobre papel quadriculado, alternando com tela do software.
- **As duas aulas de IA** mostram o mesmo princípio por outro lado: **referência controla resultado** (personagem, figurino, local, luz; vídeo de referência para mover a câmera).
- **Para o Club Martech (processo, não estilo):** antes de animar, **reunir referências, esboçar e decidir o design**; "design primeiro, animação depois". Já incorporado na etapa "Dialeto e variantes" de `producao-de-video`.

### 9. Processo montado do vazio ao completo (`processo-montado`) — proposta
**Visto em:** explicadores e "receitas" de prompt-motion.com (técnica descrita, sem copiar prompt).
- Começa na tela vazia; cada peça entra com o seu rótulo ou medida, na ordem do raciocínio, até o sistema completo (um funil, uma UTM, uma stack de ferramentas, um fluxo de dados).
- A câmera acompanha a peça nova; no fim, recua para mostrar o todo. Um ator persistente (cursor, linha) liga as peças.
- **Para o Club Martech:** é o "mapa do sistema" em movimento — combina com aula e com explicador de ferramenta.
- **Recuo final aceito:** no fim, a câmera recua para o mapa inteiro, mesmo que no 9:16 os nós de 2º nível fiquem pequenos. O recuo mostra o todo, não é para ser lido palavra a palavra. Condições: cada nó já foi lido grande quando entrou; o recuo dura ≤ 2 s antes do cartão final; o título do mapa e o nó central seguem legíveis a 360 px.
- **No 9:16, mapa com no máximo 2 colunas e pills ≥ 52 px no mundo.** Árvore larga (3–4 ramos lado a lado) obriga a câmera a recuar e o texto cai abaixo de 42 px nativos; em 2 colunas empilhadas (ex.: coluna "Inovação" e coluna "Tecnologia", ligações entre elas por cima ou pela calha), a montagem e o plano médio ficam com fonte × escala da câmera ≥ 42 px. Conteúdo entre ~15 % e ~75 % da altura, sem terço vazio por mais de 1 s; nada nas zonas vermelhas da folha do celular.

### 10. Fala construída em tipografia (`fala-construida`) — aprovado
**Visto em:** peças de tipografia sincronizada à fala em prompt-motion.com.
- As deixas seguem a **fala** (frase e pausa), não a batida; a frase fica legível antes de virar forma; cada palavra tem papel estrutural (sujeito grande, verbo em movimento).
- Usa uma **imobilidade deliberada de ~0,4 s** antes de cada virada: **exceção aprovada** à regra "nada para por completo" (guia de prompt da skill `producao-de-video`, §4 regra 1), só neste dialeto. Condições do teste aprovado: a pausa cai em silêncio real da voz, a frase está completa e legível, para a tipografia, a malha e o granulado, e o rosto continua vivo. Pausa sem silêncio na fala não entra (a virada vai direto).

## Padrões que se repetem (≥ 3 vídeos) — o que há de mais forte

| Padrão | Onde | Como usar |
| --- | --- | --- |
| **Cartão final sóbrio:** logo centrado, pequeno, sobre cor chapada (azul, laranja, creme, branco, preto), segurado **1,5–2+ s** | Base44 ×3, Anthropic, OpenAI, Webflow, Minima, Journey | nosso cartão final já cumpre; segurar mais e simplificar |
| **Texto como protagonista:** linhas curtas, uma ideia por tela, entrada palavra a palavra, **uma palavra colorida** | OpenAI, Anthropic, Base44, Pink Venom | legenda já faz; usar a palavra violeta como "pivô" da frase |
| **Dispositivo de prompt + cursor** | Base44, Anthropic, OpenAI | mostrar "digitar → o sistema responde" para explicar método |
| **Bumper em cor chapada** no início e no fim | Base44 ×3 | violeta chapado de 0,5–1 s com logo, no gancho e no fim |
| **Atos de escuro e claro** (tom técnico → tom aberto) | Webflow, Minima, Pink Venom | usar para dar curva de energia; contar as trocas |
| **Micro → macro** (ponto que vira mundo) | seven ×4, Minima | abertura de vinheta; começa pequeno, cresce, título por último |
| **Título por último**, pequeno | seven ×5 | em vinheta, revelar o nome da marca depois da ideia |
| **Paleta curta:** 1 fundo + 1 família de acento | todos | já é regra nossa |
| **Respiro em preto/branco com texto minúsculo** entre trechos | hello seven, Comma, Journey | cartela de 0,4–0,8 s para separar capítulos |

## Duração e cadência vistas

Peças de marca: 45–78 s (Base44, OpenAI, Anthropic), 1:30–1:38 (filmes de estúdio). Peças autorais de motion: 21–56 s. Em quadros por segundo de mosaico, a troca de cena típica fica entre **1,5 e 4 s** nos filmes de produto e **0,5–1,5 s** nas peças de tipografia cinética. Nossa vinheta de 30 s está na faixa certa; um filme de produto de 60 s pede 12–18 composições.

## Como escolher

| O vídeo é… | Dialeto |
| --- | --- |
| mostrar o método ou o produto (formação, ferramentas) | 1 `prompt-ui` (+ 3 se tiver o apresentador falando) |
| manifesto de marca, chamada de turma | 2 `manifesto-real` ou 7 `jornada-continua` |
| apresentador explicando com apoio visual | 3 `apresentador-colagem` |
| abertura/vinheta de aula, evento ou série | 4 `luz-cosmica` |
| explicar um conceito abstrato em até 25 s | 5 `objeto-monocromatico` |
| Reels narrado, frase por frase | 6 `tipografia-cena` |
| compartilhar processo/bastidor | 8 `processo-de-estudio` |

Misturar dois dialetos é normal (um domina, outro tempera). Registre a escolha no plano de edição (referência de direção editorial da skill `producao-de-video`).

## Modelo pronto: `apresentador-mista` (aprovado)

A forma de `apresentador-colagem` que virou padrão: o apresentador falando, abertura com zoom out no rosto, botões das áreas nas cores dos temas, rosto em tela cheia que encolhe para o cartão, janela de interface, túnel de anéis, B-roll com rosto em círculo, mapa que desbloqueia, doca de diagramas do curso e cartão final preto. Para roteirizar nesse formato, escreva um beat por cena dessa lista; a produção usa o modelo `apresentador-mista` da skill `producao-de-video`.

## Direção por beat — repertório Méliès

Use [Méliès — Cinematic Techniques](https://melies.co/cinematic-techniques) como vocabulário de plano, não como novo framework de narrativa nem como catálogo de presets aprovados. Preserve a tese, a prova, o gancho e o contrato de três colunas da skill. Especifique **na coluna visual**: função do beat → estado inicial → uma ação legível → comportamento da câmera ou das camadas → estado final → vínculo com a próxima cena. Associe som ao evento na coluna de áudio só quando ele ajudar a perceber a mudança. Para gravar, gerar um B-roll autorizado ou compor, entregue o detalhamento à tabela de cenas de produção, sem abrir colunas novas no roteiro.

| Escolha editorial | Direção reutilizável | Reprove se… |
| --- | --- | --- |
| **Lousa** — causalidade e regra de decisão | Vista superior e câmera fixa; um traço por relação, com alerta de estado por forma e texto. Referências: [Overhead](https://melies.co/cinematic-techniques/camera-angles/overhead) e [Sketch](https://melies.co/cinematic-techniques/viral-looks/sketch). Lousa já é direção do Club; não é um preset Méliès. | As duas saídas só se distinguem pela cor, ou a mão esconde o resultado. |
| **Neobrutalista** — contraste entre conceitos/estados | Blocos chapados e contornos com hierarquia, contraste tipográfico e um estado dominante por vez. [Two Color](https://melies.co/cinematic-techniques/viral-looks/two-color) e [Negative Space](https://melies.co/cinematic-techniques/composition/negative-space) ajudam a limitar a composição, sem substituir a direção do Club. | As duas chamadas disputam a leitura ou a sombra se torna mais importante que o contraste do conceito. |
| **Colagem** — metáforas, documentos e passagem de contexto | Use [Collage](https://melies.co/cinematic-techniques/effects/collage) e [Mixed Media](https://melies.co/cinematic-techniques/effects/mixed-media): textura, bordas visíveis e profundidade modesta. Cada recorte precisa explicar, identificar ou provar algo. | Asset de terceiro sem direitos, recorte decorativo ou artefato simulado apresentado como evidência real. |
| **Tech Noir** — ambientação, tensão tecnológica e revelação | [Tech Noir](https://melies.co/cinematic-techniques/genre-looks/tech-noir) + [luz motivada](https://melies.co/cinematic-techniques/lighting/motivated-lighting): a tela realmente ilumina o metal ou uma região da cena; o roxo é pontual onde a identidade pede. O mascote da marca segue a finalidade permitida no guia de marca, sem entrar em oferta/anúncio por associação com o estilo. | Só há um filtro roxo, o objeto que explica não se lê, ou o look altera a regra visual da pauta. |

**Piloto já previsto em produção — “Disparar um evento não é o mesmo que medir uma conversão”:** mantenha fala e duração iguais entre Lousa e Neobrutalista. Na Lousa, traço do evento → condição → duas saídas com rótulos distintos. No Neobrutalista, um bloco neutro de entrada → diferença explícita entre os estados. A cena passa quando o quadro final permite distinguir evento de conversão no celular, com ou sem áudio. Use “Exemplo simulado” e não invente resultado de conta real. Colagem só entra nesse piloto se um recorte autorizado adicionar informação.

**Não mudar as fontes anteriores:** estrutura de roteiro, didática, gancho e variantes permanecem nas referências já adotadas; Méliès resolve **como mostrar**, não **o que afirmar**. Filmes, prévias, prompts e efeitos de terceiros continuam como links de estudo, sem importação automática para o acervo.
