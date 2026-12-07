# Design de movimento no roteiro — ponte para a skill `motion-design`

Abra ao escrever a **coluna de direção**, depois de ter o áudio. A skill `motion-design` (externa, de terceiros; instale à parte) é a base de princípios de movimento do acervo: **pilares, emoção → movimento, arquétipo, coreografia, Disney adaptado**. Ela foi escrita para **interface** e mede em milissegundos. **No vídeo, use a proporção, não o número**: as durações de vídeo vêm de [`transicoes-e-coreografia.md`](transicoes-e-coreografia.md).

## Quando abrir cada arquivo da `motion-design`

| A direção precisa de… | Abra (na pasta da skill `motion-design`) |
| --- | --- |
| decidir **o que o beat deve fazer sentir** | `director/emotion-mapping.md` |
| escolher **um arquétipo** para o vídeo inteiro | `director/motion-personality.md` |
| montar a **micro-história** de um movimento (antecipa → age → reage → assenta) | `director/narrative-structure.md` |
| vários elementos no mesmo quadro: **quem lidera, de onde entram, quanto escalonar** | `director/choreography.md` · `patterns/multi-element.md` |
| a "física" do movimento (antecipação, acompanhamento, arcos, exagero) | `director/disney-principles.md` |
| qual **propriedade** animar (posição, escala, opacidade, cor) | `reference/property-selection.md` |
| conferir o beat pronto | `reference/quality-checklist.md` |

Não carregue a skill inteira (~56 KB): abra **um** arquivo pela pergunta da vez.

## 1. Três pilares, por beat

Antes de escrever a célula de direção, responda as três perguntas da `motion-design`. As respostas viram a própria instrução.

| Pilar | Pergunta | Vira, na célula |
| --- | --- | --- |
| **Intenção emocional** | o que o espectador deve **sentir** neste bloco? | o easing, a velocidade e a amplitude |
| **Narrativa visual** | qual a micro-história? (preparação → ação → resolução) | a ordem dos elementos e a saída |
| **Ofício** | como fica crível? | o acompanhamento, o arco e a camada secundária |

## 2. Emoção → movimento, por tipo de beat

Tradução da tabela de emoções da `motion-design` para a espinha do roteiro:

| Beat | Emoção-alvo | Caminho | Easing | Andamento (proporção) |
| --- | --- | --- | --- | --- |
| **Gancho** | surpresa, impacto | radial para fora, escala que estoura | `expo.out` | rápido, curto |
| **Problema, agitação** | urgência, tensão | retas e angulares, cortes secos | `ease-out` firme | rápido |
| **Virada** | confiança | horizontal e direto (jornada, progresso) | `power3.out` | médio |
| **Prova, dado** | controle, precisão | gráfico que cresce, contagem, quase mecânico | `power2.out` (ou quase linear só em barra de dado) | médio, legível |
| **Respiro** | calma | curva suave ou quase parado | `sine.inOut` | lento |
| **Clímax** | impacto, alívio | radial, zoom through | `expo.out` + assentamento | o mais longo do vídeo |
| **CTA** | confiança, elegância | sobe (crescimento), assenta sem quicar | `power3.out` | médio, com tempo de leitura |

Quando o movimento é de algo que **já está na tela** (cartão que muda de lugar, câmera que vai de um enquadramento a outro), troque o ease de entrada por uma curva que parte do repouso e nomeie-a na célula: **Freio longo** (pousa devagar), **Pico** (passagem com estalo), **Arranque tardio** (saída que acelera), **Deriva** (respiro). Os valores, o pico de cada uma e o código ficam na skill `producao-de-video` (curva pelo pico de velocidade).

Os caminhos também falam: **subir** = crescimento ou conquista · **descer** = peso ou gravidade · **horizontal** = jornada · **diagonal reta** = propósito · **radial para dentro** = foco.

## 3. Um arquétipo por vídeo

A `motion-design` pede **um** arquétipo (Brincalhão, Premium, Corporativo, Energético) e três constantes: um easing de assinatura (80% das animações), três durações (rápida, padrão, lenta) e um padrão de entrada. A proposta para a marca está em [`transicoes-e-coreografia.md`](transicoes-e-coreografia.md) §1 (**Energético com acabamento Premium**, ainda uma proposta).

Por dialeto do roteiro (ver `direcao-de-arte-minimalista.md`): **produto ou premium → Premium** · **editorial ou explainer → Corporativo** · **tipográfico ou social curto → Energético** · **humor → Brincalhão**. Declare o arquétipo na ficha e **não misture dois no mesmo vídeo**.

## 4. Proporções que valem também em vídeo

| Princípio (`motion-design`) | Como escrever no roteiro |
| --- | --- |
| **A entrada dura mais que a saída** (30–50% a mais) | "entra em 0,5 s, sai em 0,3 s" |
| **Distância escala duração** (o dobro da distância ≈ 1,3× o tempo; o quádruplo ≈ 1,6×) | atravessar o quadro inteiro pede mais tempo que um deslize curto |
| **Micro-história do movimento**: antecipação 15–20% · ação 30–40% · reação 15–20% · assentamento 20–25% | clímax: "recua 10 px → BATE → os vizinhos recuam em onda → assenta" |
| **Regra de 1/3 (distância)**: nada percorre mais de 1/3 do quadro sem ponto intermediário | movimento longo ganha curva, troca de velocidade ou parada |
| **Regra de 1/3 (densidade)**: com 3 ou mais elementos, no máximo 1/3 ativos ao mesmo tempo | é a regra 3 da skill (máximo de 2 animando) |
| **O herói lidera**: maior deslocamento e easing mais marcado; o apoio é mais discreto em tudo | nomeie o herói do bloco na célula |
| **Origem espacial única**: tudo entra da mesma direção ou do mesmo ponto | "os três ícones sobem da base, um depois do outro" |
| **Contramovimento**: o herói vai para a esquerda e o fundo desliza 20–30% para a direita | dá peso sem acrescentar elemento |
| **Propriedade mínima**: uma propriedade é direto, duas é polido, três ou mais tende a pesar | entrada típica: deslocamento + opacidade (+ escala leve) |
| **Mudança importante não é só opacidade** | estado novo ganha escala, cor ou posição, não apenas fade |
| **Acompanhamento**: elementos filhos chegam 50–150 ms depois do pai | o rótulo assenta logo depois da barra |

## 5. Camadas — e o conflito com o fundo sólido

A `motion-design` pede três camadas: **primária** (o que o olho segue), **secundária** (sombra, ícone que se ajusta) e **ambiente** (vida de fundo). O `transicoes-e-coreografia.md` vai além e proíbe fundo sólido chapado (pilha de 5 camadas: malha → mídia → gráficos → cor → granulado).

**Reconciliação para esta skill:** no dialeto **minimalista ou tipográfico**, que é o do briefing original (cores sólidas, espaço negativo), **o fundo sólido é a estética, não um defeito**. A camada de ambiente fica **mínima**: granulado leve, pulso de 1–2% no fundo ou nada. Nos dialetos **produto/premium e editorial**, vale a pilha completa de `transicoes-e-coreografia.md`. Declare a escolha na ficha ("camadas: mínimo" ou "pilha completa").

## 6. A célula de direção com os princípios

Ordem: **[emoção] herói → posição/escala → verbo + propriedade → easing e duração → reação secundária → saída.**

> *[impacto] "7 dias" (herói), branco, 280 px, centro. **CRAVA**: recua 3% e estoura para 100% (escala + opacidade, `expo.out`, 0,4 s). Os dois rótulos ao lado recuam 8 px em onda (+60 ms). Assenta 0,2 s. Sai acelerando para a esquerda (0,25 s, `power3.in`) e o fundo desliza 20% para a direita.*

A tag de emoção entre colchetes é opcional, mas ajuda quem produz e mantém a coerência do arquétipo.

## 7. Checagem (da `motion-design`, reduzida ao roteiro)

- [ ] Emoção definida **antes** das propriedades, em cada beat
- [ ] Um arquétipo no vídeo todo, declarado na ficha
- [ ] Nenhum movimento espacial linear; entrada desacelera, saída acelera
- [ ] Peça parada na tela que muda de lugar parte do repouso (Freio longo, Pico suave), não de um ease de entrada
- [ ] Uma curva de assinatura em ~80% dos movimentos, declarada na ficha
- [ ] Entrada ≥ saída; duração proporcional à distância
- [ ] Herói claro por bloco; o resto escalonado, da mesma origem
- [ ] Mudança importante não é só opacidade
- [ ] Informação crítica não depende só do movimento (ela também está no texto ou na voz)
- [ ] O vídeo aguenta ser visto pela centésima vez (sem efeito que cansa)
