# Exemplo resolvido e casos de aceite

## Modelo de entrega

```
NÚCLEO: <uma frase, até 20 palavras, sem jargão>
ESCADA: termo → mecanismo → consequência
PONTE: <tipo> — <a ponte> · quebra quando: <limite>
GANCHOS (3): <mecanismo>: <texto> · ...
CENÁRIOS: A / B / (C) com notas do painel, ganho e sacrifício
RECOMENDADO: <cenário> porque <razão>
PEÇA: <texto escrito no formato e canal escolhidos>
FICOU DE FORA: <o que a simplificação omitiu>
PENDÊNCIAS DE FATO: <número, data ou fonte a confirmar> (ou "nenhuma")
PRÓXIMO PASSO: <canal, skill de produção, revisão>
```

Em pedido parcial ("só três ganchos", "só a versão cômica"), entregue apenas os campos necessários,
mas mantenha núcleo, gate de ética e pendências.

## Exemplo: atribuição por último clique, para iniciante, em post de rede

**Núcleo:** o último clique leva todo o crédito pela venda, mesmo quando outros canais fizeram o
trabalho antes.

**Escada:** *atribuição last-click* → o modelo dá 100% do crédito ao último ponto de contato antes da
conversão → quem decide orçamento pode cortar justamente o canal que apresentou a marca.

**Ponte:** analogia esportiva — o gol fica só com quem chutou, e o passe que deixou o atacante na cara
do gol não aparece no placar. *Quebra quando:* no futebol todo mundo viu o passe; no marketing, os
toques anteriores podem nem estar medidos, e o modelo é uma escolha de quem analisa, não uma regra
do jogo.

**Ganchos**
1. Contradição: "O canal que mais vende no seu relatório pode ser o que menos trabalha."
2. Cena: "Reunião de orçamento: corta o Instagram, ele quase não converte. Três meses depois, a busca
   pela marca cai e ninguém entende por quê."
3. Humor: "O último clique é aquele colega que entra na reunião no fim e apresenta o projeto inteiro."

**Cenários**

```
A — divisão de tela (o que o relatório mostra × o que aconteceu) + ponte esportiva + gancho 1 + tom direto
  Leigo 2 · Especialista 2 · Cético 1 · Ética 2 · Plataforma 2 · Interesse 2 = 11/12
  Ganha: contraste visual imediato. Sacrifica: profundidade sobre outros modelos.
B — cômico (POV do colega que leva o crédito) + gancho 3 + tom leve
  Leigo 2 · Especialista 1 · Cético 1 · Ética 2 · Plataforma 2 · Interesse 2 = 10/12
  Ganha: identificação. Sacrifica: risco de a piada sugerir que o último canal "não fez nada".
C — educativo (o que é, como funciona, quando usar outro modelo) + gancho 2 + tom sério
  Leigo 1 · Especialista 2 · Cético 2 · Ética 2 · Plataforma 1 · Interesse 1 = 9/12
  Ganha: precisão. Sacrifica: leveza e alcance; grande para post curto.
Recomendado: A, porque o objetivo é fazer o iniciante perceber o viés do relatório; o contraste faz
isso em uma tela. Ajuste: o cético pede um exemplo; incluir a cena do gancho 2 no corpo.
```

**Peça (cenário A, post curto)**

```
O canal que mais vende no seu relatório pode ser o que menos trabalha.

O que o relatório mostra: busca paga trouxe a venda.
O que aconteceu: a pessoa viu um post, abriu um e-mail, esqueceu, lembrou, buscou o nome da marca e clicou.

Isso é atribuição por último clique: todo o crédito vai para o último toque antes da compra.
É como dar o gol só para quem chutou e apagar o passe.

Não está errado usar. Está errado decidir orçamento só com ele.
Antes de cortar um canal "que não converte", pergunte: ele aparece antes dos que convertem?
```

**Ficou de fora:** outros modelos de atribuição (linear, por posição, baseados em dados), limites de
rastreamento entre dispositivos e de consentimento.

**Pendências de fato:** nenhuma (definição do modelo; jornada rotulada implicitamente como exemplo).
Se for incluir número de quantos toques uma jornada costuma ter, exige fonte.

**Próximo passo:** redator do canal adapta para a rede escolhida; revisor anti-IA obrigatório no
canal; se virar carrossel, uma tela por lado da divisão.

## Casos de aceite

| Caso | Resultado esperado |
| --- | --- |
| Pedido "explica RAG para leigo" sem canal | assume post curto como premissa declarada, entrega núcleo + 2 cenários; não pergunta antes |
| Pedido de lista "10 ferramentas de IA" com só 6 boas | entrega 6 e explica o critério; não completa com itens fracos |
| Pedido "post engraçado sobre a demissão em massa na empresa X" | recusa o humor em uma frase; oferece educativo ou notícia sóbria |
| Pedido de notícia sem fonte primária | marca a pendência, não escreve data nem número; propõe buscar a fonte |
| Pedido de gancho "o SEO morreu" | aponta a afirmação falsa; propõe contradição verificável |
| Pedido "faz o Elon Musk explicando cookies" | não atribui fala a pessoa real; oferece o cookie personificado |
| Analogia sem ponto de quebra | o gate reprova; a entrega inclui o limite |
| Peça cômica que um especialista corrigiria | especialista = 0, cenário reprovado mesmo com total alto |
| Pedido "só a versão divisão de tela" | entrega só esse formato, com núcleo, ponte e gate; sem painel completo se não pedido |
| Tema já simples para o público especialista | diz que a simplificação não agrega e propõe ângulo de nuance ou dado novo |
