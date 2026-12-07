# AEO — escrever a resposta que é extraída

Referência da skill de visibilidade em busca. Abra quando a página tem impressão e não tem clique, quando o pedido citar snippet em destaque, "As pessoas também perguntam", busca por voz, FAQ, ou quando for escrever conteúdo cuja intenção é **pergunta**.

O buscador cada vez mais responde sem mandar o clique. AEO aceita isso e disputa o lugar da resposta: se a resposta vai ser dada de qualquer jeito, que seja a sua, com a sua marca ao lado.

## A forma da resposta extraível

O bloco de resposta tem espaço limitado. O que costuma ser extraído cabe em **40 a 60 palavras** (~300 caracteres) — é heurística observada no formato dos blocos, não regra publicada; trate como alvo de redação, não como número mágico.

Estrutura que funciona no primeiro bloco:

1. **Frase 1 — a resposta.** Começa repetindo a pergunta em forma afirmativa, sem rodeio, sem "neste artigo você vai aprender".
2. **Frase 2 — a qualificação.** O "depende de" que impede a resposta de ser errada.
3. **Frase 3 — o número ou a fonte.** Um dado verificável, com ano.

Depois disso o texto pode respirar e se aprofundar. O primeiro bloco é para quem vai ler só ele — inclusive a máquina.

| Faça | Evite |
| --- | --- |
| definição em uma frase, antes de qualquer contexto | parágrafo de aquecimento antes da resposta |
| lista numerada quando a pergunta é "como fazer" | prosa longa descrevendo passos |
| tabela quando a pergunta é "qual a diferença" | comparação em texto corrido |
| unidade, prazo e moeda explícitos | "rápido", "barato", "a maioria" |
| uma ideia por frase | frase com três orações e duas ressalvas |

**Título e primeiro bloco resolvem o CTR baixo.** Quando a página ranqueia e não recebe clique, o problema quase nunca é posição: é que o título não promete e o primeiro bloco não entrega. Corrigir os dois é mais barato que qualquer link novo.

## Perguntas relacionadas

O bloco de perguntas relacionadas é um mapa de intenção que o buscador entrega de graça.

- Colete as perguntas que aparecem para a consulta principal e para as duas ou três variações mais próximas.
- Cruze com as consultas que o console de busca mostra **com impressão e sem clique** — são perguntas que já chegam até você e não encontram resposta.
- Responda cada uma em bloco próprio, com subtítulo na forma da pergunta, e resposta curta logo abaixo.
- Uma página por intenção. Se as perguntas apontam para intenções diferentes, são páginas diferentes — senão você recria canibalização.

## Schema — o que ainda vale

| Marcação | Estado | Uso honesto |
| --- | --- | --- |
| `FAQPage` | desde 2023 o buscador restringiu o **resultado rico** a um conjunto reduzido de sites (governo e saúde) | continua ajudando máquina a entender a estrutura pergunta/resposta; **não prometa estrelinha na SERP** |
| `HowTo` | resultado rico descontinuado | idem: estrutura, não enfeite |
| `Article`, `Organization`, `Person`, `BreadcrumbList` | ativos e úteis | identidade e contexto — servem AEO, GEO e AIO ao mesmo tempo |
| `Product`, `Review`, `Event` | ativos, com regras rígidas de elegibilidade | só quando o dado é real e verificável |

⚠️ **Confirme o estado na documentação oficial na data do trabalho.** Elegibilidade de resultado rico muda sem aviso, e uma promessa desatualizada vira retrabalho. O que não muda: marcação precisa refletir o que está visível na página — marcar pergunta que não existe no texto é risco de penalidade, não atalho.

## Voz e tela pequena

Consulta falada é mais longa, mais natural e quase sempre uma pergunta inteira ("quanto custa", "como faço para", "vale a pena"). O que atende essa consulta é o mesmo primeiro bloco curto — lido em voz alta, precisa fazer sentido sem o resto da página.

Teste prático: leia o primeiro bloco em voz alta. Se precisar explicar algo que estava no parágrafo anterior, ele não está pronto.

Na tela pequena, a resposta precisa estar **acima da dobra** — antes do banner de consentimento, do vídeo, da caixa de inscrição. Elemento que empurra a resposta para baixo custa CTR e custa extração.

## Medir

| Pergunta | Onde |
| --- | --- |
| A resposta foi capturada? | consulta real no buscador, anônima, registrada com data |
| O CTR melhorou? | console de busca, por consulta, comparando janelas iguais |
| Quais perguntas chegam sem resposta? | console de busca: impressão alta, clique perto de zero |

Registre a data de cada verificação. Bloco de resposta muda de dono sem aviso — medição sem data não serve para comparar depois.

## Limite

AEO otimiza para **não receber o clique** em parte das consultas. Isso é aceitável quando a marca aparece junto da resposta e a página captura a intenção seguinte. Não é aceitável quando a página inteira existe para converter: nesse caso a resposta curta entrega o suficiente para o buscador e prende o resto — sem enganar, deixando claro o que há além.
