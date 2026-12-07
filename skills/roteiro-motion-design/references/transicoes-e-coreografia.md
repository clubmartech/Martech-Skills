# Transições, coreografia e entrega — como a imagem se move entre cenas

Abra ao escrever a coluna de **direção de arte/motion** ou ao revisar um vídeo pronto. O movimento atômico (easing, runtimes) é da `hyperframes` (`references/motion.md`, `references/runtimes.md`); a skill externa `motion-design` (LottieFiles) traz os princípios de animação de interface (Disney adaptado, arquétipos, escalonamento). Aqui ficam as regras de **transição entre cenas, ritmo e conferência**, destiladas de produções de lançamento reais e adaptadas ao Club Martech. Fontes: [fontes-e-referencias.md](fontes-e-referencias.md).

## 1. Personalidade de movimento do Club Martech (proposta)

A skill `motion-design` pede **um arquétipo por projeto**. Proposta para a marca (ainda não decidida): **Energético com acabamento Premium** — a marca é desafiante e ambiciosa, mas fala de sistema, não de festa.

| Constante | Valor proposto | Como aparece |
| --- | --- | --- |
| Easing de assinatura (80% das animações) | entrada `expo.out`/`power3.out`; saída `power3.in`; permanência `sine.inOut` | nada linear em movimento espacial |
| Paleta de durações | rápido 0,25 s · padrão 0,5 s · lento 1,0 s | clímax pode ir a 1,2 s |
| Overshoot | 0–10% (`back.out(1.6)` só em logo, pill e botão) | erro e alerta não têm overshoot |
| Entrada de assinatura | sobe 40–50 px + opacidade + leve escala, em stagger | todo texto e cartão |
| Camadas | primária (o que o olho segue) + secundária (sombra, ícone) + ambiente (malha, granulado) | cena plana = faltou camada |

## 2. As seis regras de transição

1. **O primeiro plano vira a transição.** Um título, logo ou forma cresce e atravessa a câmera (com desfoque direcional) enquanto a próxima cena já está no lugar por baixo. Nunca há quadro vazio entre cenas.
2. **Um ator persistente.** Um cartão, cursor, linha ou forma mantém identidade entre as cenas. Revelações sem ligação em fila parecem apresentação de slides, por melhor que cada uma seja. (No vídeo de 30 s, o anel e o cartão da webcam e as linhas de conexão cumprem esse papel.)
3. **Densidade vem de hierarquia:** um movimento principal, staggers de apoio em cartões e rótulos, detalhe terciário fino (varredura de borda, ponto que corre) — tudo sobreposto. Não pare e recomece o quadro inteiro a cada batida.
4. **Mude de velocidade, não derive em ritmo constante:** alvo legível → saída rápida → chegada que desacelera. Entra devagar o suficiente para ler, sai depressa.
5. **Suave não é só dissolver.** Corte seco funciona quando sujeito, escala, direção e material combinam e o movimento continua depois do corte.
6. **Causa → efeito visível.** Varredura produz achados; prompt produz artefato; botão produz estado. Toda ação animada tem de produzir um resultado na tela.

**Continuidade na fronteira (lição de produção):** quem sai só sai **quando quem entra já está na tela**; nenhum quadro só de fundo entre duas cenas. Anote o estado exato de cada fronteira (posição, escala, cor, o que continua). Nenhum evento sonoro/visual a menos de 0,2 s de uma troca de fundo.

**Escuro↔claro por opacidade passa por cinza.** Um crossfade de slide branco sobre fundo preto mostra um cinza chapado no meio. Cubra a troca com um elemento grande na frente (cartão, listras), ou entre por círculo/íris, ou use a janela de 2–3 quadros de um clarão deliberado (e conte as trocas: ≤ 3 por segundo).

## 3. Catálogo de mecanismos (movimentos reutilizáveis)

| Mecanismo | O que faz | Equivalente no kit HyperFrames |
| --- | --- | --- |
| Voo do primeiro plano | claim/logo escala além da câmera e revela a cena seguinte já posicionada | zoom + `blur` no wrapper; `transitions-scale` |
| Logo-portal | a forma da marca cresce até o buraco virar o quadro seguinte | máscara SVG no logo; `hyperframes` (`references/motion.md`) |
| Seleção → expansão | o item escolhido cresce e vira a área de trabalho da cena seguinte | `Flip` / zoom com limite de borda (receitas) |
| Resultado que se materializa | casca aparece, regiões internas preenchem em ordem | stagger por região |
| Trilhos persistentes | linhas sobrevivem à troca de texto e ligam dois estados | `constellation-hub`, `outline-draw`, `vox-annotate` |
| Tela contínua | câmera passeia por um layout; o item selecionado fica nítido, vizinhos desfocam | holofote com `--sx/--sy/--sr` (usado no vídeo de 30 s) |
| Anel de artefatos | itens pequenos orbitam uma frase central estável | `kinetic-center-build` |
| Pilha/leque de cartões | telas chegam e se sobrepõem; um vira coleção ou o contrário | cartas 3D com `rotationY` (usado) |
| Dobra em perspectiva | painel dobra numa tira luminosa; o próximo sobe dela | `transitions-distortion` |
| Camadas explodidas | produto se separa em camadas e recombina | stagger em `z`/`y` |
| Muro → um ator | excesso de informação colapsa num sujeito claro | colapso para o hub (usado em 20,15 s) |
| Tomada de campo de cor | nuvem de gradiente preenche o quadro numa passagem de marca (use uma vez) | `mesh-gradient-bg`, `light-leak` |
| Glitch RGB | estalo curto em palavra-chave ou corte | `rgb-glitch-text`, `glitch` |
| Varredura de luz | faixa de luz cruza texto/logo uma vez | `shimmer-sweep`, `text-shimmer`, `light-sweep-pass` |
| Inundação de cor | a cor nasce de um objeto, cobre os quatro cantos em 0,30–0,35 s e encolhe dentro do objeto seguinte, levando uma cópia do texto; com menos tempo vira clarão. Camada acima dos cartões. **Uma vez por vídeo**, na cor da marca | componente próprio (sem bloco equivalente no catálogo) |

Instale com `npx hyperframes add <nome>` e leia o HTML do bloco antes de religar; todos vêm do catálogo da HyperFrames (386 itens, `npx hyperframes catalog <termo>`).

## 4. Coreografia — números que valem

- **Regra de 1/3 (distância):** nenhum movimento percorre mais de um terço da tela sem uma mudança de keyframe.
- **Regra de 1/3 (elementos):** com 3+ elementos, no máximo um terço se move ao mesmo tempo. (Casa com a regra do roteiro: ≤ 2 animando por vez.)
- **Orçamento de stagger:** micro 20–40 ms (grade, lista) · padrão 50–100 ms (cartões) · dramático 100–200 ms (herói). **Stagger total < 500 ms.**
- **Entrada > saída:** entradas 30–50% mais longas que saídas (~20 quadros × ~10).
- **Escalar a duração pela distância:** 100 px = base; 200 px = ×1,3; 400 px = ×1,6.
- **Contramovimento:** se o herói vai à direita, o ambiente vai à esquerda a 20–30% da velocidade.
- **Direção como linguagem:** diagonal = propósito; vertical = crescimento/peso; horizontal = progresso; curva = amigável; ângulo = tensão.

## 5. Ritmo e composição de um vídeo de 30 s

- 12–15 composições; blocos de 1,4–3,5 s; **nenhuma parada total > ~0,6 s**, salvo as poucas cenas de leitura (que ganham empurrão lento de 3–5%).
- **Quadro 0 já é uma composição acabada**, não uma palavra meio entrando; algo se mexe nos primeiros 15 quadros.
- **Esquema de cena:** golpe → pausa (15–20 quadros) → construção → golpe. O contraste "movimento rápido → parada → próximo movimento" parece caro; movimento constante parece amador. Ao menos **3 momentos de parada** por vídeo. **Parada é do movimento principal, não do quadro:** durante ela continua um idle de 1–2% de escala ou deriva lenta; quadro idêntico por mais de ~1,2 s lê como travado (regra "nada para por completo" do guia de prompt da HyperFrames, na skill `producao-de-video`, §4).
- Elemento novo a cada ≤ 90 quadros (3 s). Cartão final: 1,5–2 s legíveis com deriva leve.
- **Pilha de 5 camadas em toda cena:** malha de fundo → mídia → gráficos/tipo → correção de cor → granulado + vinheta. Fundo sólido chapado é proibido.
- Toda imagem parada ganha Ken Burns (escala 1→1,08 + pan). Elementos que ficam > 2 s "respiram" (micro-movimento senoidal).
- **Entradas animam 2–3 propriedades juntas** (opacidade + deslocamento + escala); fade sozinho é proibido. Nada entra simultâneo: stagger de 3–6 quadros.
- **Cor de destaque (herói) em no máximo um elemento por quadro** e glow só nele; mais de um brilhando vira "Las Vegas". Conflita com o uso de vários acentos no teste de 30 s — confira a spec de vídeo do guia de marca (decisão pendente).
- Desfoque de movimento nos movimentos rápidos; com amostragem curta, objeto muito veloz mostra "fantasmas": use desfoque direcional no próprio objeto.

## 6. Checklist antes de entregar (rode contra todo vídeo)

- [ ] Nenhum easing linear em movimento espacial; todo `interpolate`/tween com limite
- [ ] Entradas com 2–3 propriedades, escalonadas; saídas animadas e mais curtas
- [ ] Todo still com Ken Burns; movimentos rápidos com desfoque
- [ ] Pilha de 5 camadas presente
- [ ] Cor herói em ≤ 1 elemento por quadro
- [ ] Fonte de display com peso ≥ 600 nos títulos; espaçamento entre blocos grandes em **px**, não em `em` (`em` resolve contra a fonte do pai e quebra)
- [ ] ≥ 3 momentos de parada, cada um com idle ambiente (nunca quadro congelado)
- [ ] Som nos golpes principais, cortes na batida (ver a referência de sonoplastia da skill `producao-de-video`)
- [ ] Texto dentro da zona segura; nada encostando na borda; ícone desenhado em SVG/CSS na paleta (emoji vira glifo colorido da plataforma e fura a regra da cor)
- [ ] Fonte da marca carregada (`@font-face` do arquivo); "título com cara de Arial" = fonte não carregou
- [ ] **Renderizar, extrair quadros, olhar cada um, corrigir, renderizar de novo.** `npx hyperframes snapshot --at …` e `ffmpeg -ss T -i video.mp4 -frames:v 1`. Antes de olhar, confirme que o arquivo é o novo (`--overwrite`)
- [ ] O total de quadros bate com duração × fps; senão não monte o MP4
- [ ] Primeiro quadro de cada cena com o objeto principal já visível (nada de cena abrindo vazia)
- [ ] Nenhum trecho parado acima de 1,5 s fora do cartão final (medido, não estimado)
- [ ] Conferir em 0,25× um movimento suspeito: falha de easing invisível a 1× salta a ¼ da velocidade
- [ ] Nenhum **estalo de um quadro**: diferença entre quadros vizinhos acima de 3× a média local num movimento contínuo é salto, não movimento
- [ ] Movimento muito rápido: considere **desfoque por subquadros** (4 subquadros por quadro, 8 nos mais rápidos, misturados com `ffmpeg -vf tmix`; o que está parado fica nítido). **Ainda não testado no nosso render** — teste num trecho curto antes de usar no vídeo inteiro

## 6b. Entrada, hierarquia e acento (lição do plugin Edit Labs AI, `paullabs/edit-labs-ai`, ideias reescritas — o repositório não declara licença)

- **A cena nunca abre vazia.** O corte É a revelação: no primeiro quadro o objeto principal já está em voo (≈80% do caminho), não começando a entrar. No GSAP: posicione o `fromTo` **antes** do `data-start` da cena (`t0 − 0,25 s`) ou comece do meio do caminho. Vindo de corte seco, o vazio fica exposto; vindo de clarão, o estouro esconde os primeiros quadros. Confira o primeiro quadro: vídeo que começa preto abre vazio.
- **Acento raro é acento.** Na referência medida, 94% das linhas de legenda eram branco puro; pintar a palavra-chave em toda frase mata o recurso. Uma palavra colorida por cena, no máximo.
- **Uma novidade por estado.** Se dá para narrar a cena olhando 4 quadros (início, ¼, ¾, fim) e cada um tem exatamente uma coisa nova, a cena está certa. Algo que entra e sai entre dois quadros amostrados não aparece na folha de contato: confira a lista de eventos, não só os quadros.
- **Objetos do mesmo tamanho não têm hierarquia.** Varie a escala e sobreponha (um grande na frente, menores atrás). **Tangente achata:** duas bordas quase se tocando não dizem quem está na frente — ou sobrepõe com sombra, ou afasta ~40 px.
- **Duas imagens de tamanho parecido lado a lado** é o pior dos dois mundos. Uma em tela cheia por vez, trocando a cada ~1 s.
- **Imagem de tela cheia nasce no formato de uso:** recortar 4:3 para 9:16 joga fora ~58% da largura. Peça ao gerador de imagem já em 2:3/9:16.
- **Antes de escrever uma palavra, pergunte que OBJETO diria aquilo** (poucas notas → maço de notas). Evidência antes de estética.
- **Troca rápida de prova dentro da mesma cena** (pessoa → documento → número): um clarão curto com desfoque entre imagens prontas, sem abrir cena nova a cada uma. A cena entra e sai uma vez só.
- **Repetir a mesma saída em toda cena vira tique.** Alterne entre corte seco, clarão com desfoque e empurrão de câmera (este para fechar ideia).
- **Medir a referência, não imitar a impressão:** legenda que "parece animada" pode ser corte seco puro, com a fluidez vinda da cadência. Extraia os quadros e meça antes de pôr easing que a referência não tem.

## 7. Verdade e marca (lições que já custaram retrabalho)

- **Número de cliente exige autorização escrita** citando número e mês; sem ela a cena sai ou usa total real medido em mês fechado, descrito exatamente, arredondado para baixo.
- **Texto dentro de tela recriada precisa existir no produto:** botão que não existe vira promessa falsa. O resto é grafismo fora da moldura.
- **Só o logo do kit de marca oficial**, nunca um arquivo antigo de site (já trouxe erro de digitação).
- **Voz de teste nunca vai para o ar.**
- **Edições simultâneas:** cada agente é dono de um arquivo; o orquestrador é dono do roteiro e do `index.html`. Depois de qualquer interrupção, rode `npx hyperframes check` antes de renderizar.
- **Etapas curtas e render intermediário por trecho** em vez de rodada gigante, para não estourar o limite de uso no meio.
