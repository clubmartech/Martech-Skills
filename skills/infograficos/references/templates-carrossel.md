# Templates de carrossel — a biblioteca editorial no Figma

Fonte: a biblioteca de templates de carrossel da marca (no Club Martech, um arquivo interno do Figma).

Esta biblioteca é o **acervo editorial já em uso** — 11 categorias de conteúdo, cada uma com carrosséis prontos. Diferente dos infográficos desta skill (vetoriais, densos, informativos), estes templates são **fotográficos e narrativos**: foto tratada ao fundo, uma frase grande por slide, leitura em sequência.

Consulte antes de criar do zero: se o pedido cabe numa das categorias abaixo, o template existente já resolve o enquadramento editorial.

---

## As 11 categorias e para que serve cada uma

| Categoria | Finalidade | Quando usar |
|---|---|---|
| **Notícias** | Fato recente do setor, com o ângulo do clube | Lançamento, aquisição, mudança de plataforma, dado de mercado que acabou de sair |
| **Narrativas** | Tese longa em sequência — o carrossel *conta* algo | Reflexão sobre comportamento, mudança cultural, "o que está acontecendo com…" |
| **Estudos de caso** | O que uma empresa fez e o que dá para aprender | Caso real, com contexto → decisão → resultado |
| **Provocativos** | Provocação que gera comentário | Opinião contrária ao consenso, pergunta desconfortável, "todo mundo faz X e está errado" |
| **Tecnologia** | Explicação de ferramenta, protocolo ou capacidade nova | IA, automação, integração, o que muda na prática |
| **Marketing** | Prática, tática ou conceito da disciplina | Funil, canal, mensagem, posicionamento |
| **Antes e depois** | Contraste entre dois estados | Como era × como é, erro × correção, amador × maduro |
| **Growth** | Crescimento, aquisição, escala | Experimento, alavanca, métrica de crescimento |
| **Negócios** | Modelo, receita, decisão de empresa | Precificação, unit economics, estratégia |
| **Produto** | Construção e evolução de produto | Descoberta, roadmap, feedback, lançamento |
| **Institucional** | A marca falando de si | Curso, comunidade, bastidor, convite |

A seção **Marca** guarda os elementos-base (logo, cores, avatar, componentes de cabeçalho) — é biblioteca, não conteúdo.

---

## Anatomia do slide

Os templates seguem uma estrutura nomeada no próprio Figma:

```
┌──────────────────────────────────────┐
│ @CLUB.MARTECH          @PORTAVOZ     │  ← cabeçalho fixo, caixa alta, pequeno
│                                      │
│  ┌────────────────────────────────┐  │
│  │                                │  │
│  │      IMAGEM PRINCIPAL          │  │  ← foto tratada, ocupa ~50–100%
│  │                                │  │
│  └────────────────────────────────┘  │
│                                      │
│  TÍTULO                              │  ← frase grande, 1 ideia por slide
│  LIDERANÇA                           │  ← subtítulo ou continuação
│                                      │
│  legenda                             │  ← texto de apoio, sublinhado quando é a tese
└──────────────────────────────────────┘
```

**Camadas nomeadas:** `Título` · `Liderança` · `Imagem Principal` · `Legenda`

---

## O que difere destes templates para os infográficos da skill

| | Templates de carrossel | Infográficos (esta skill) |
|---|---|---|
| **Base visual** | Fotografia tratada | Vetorial — formas, tipografia, dados |
| **Densidade** | 1 ideia por slide, muitos slides | Tudo numa peça |
| **Leitura** | Sequencial, deslizando | Simultânea, olhar percorre |
| **Cor** | Foto + violeta/lima em bloco sólido | Paleta semântica sobre preto/branco |
| **Produção** | Figma, manual | HTML/CSS, gerado por script |
| **Serve para** | Narrativa, opinião, notícia | Referência, comparação, processo |

**Não são concorrentes.** Um assunto pode virar carrossel narrativo *e* infográfico de referência — o carrossel convence, o infográfico é salvo para consultar depois.

---

## Padrões visuais observados que valem para os infográficos

**1. Lima `#DAFF8D` como cor de destaque sobre foto escura.** O template usa lima em texto grande sobre fundo azul/violeta escuro — combinação de contraste altíssimo (18,7:1 sobre preto). É a mesma cor que a escala semântica desta skill usa para "atenção".

**2. Cabeçalho de assinatura nas duas pontas.** `@CLUB.MARTECH` à esquerda, o @ do porta-voz à direita, caixa alta, corpo pequeno, baixa opacidade. É a mesma estrutura do `edhead()` do registro editorial — a diferença é que o carrossel assina os dois nomes.

**3. Sublinhado como marcador de tese.** Nos templates, a frase que carrega o argumento aparece sublinhada em vez de negrito. Funciona bem sobre foto, onde negrito se perde.

**4. Bloco violeta sólido como slide de respiro.** Entre slides fotográficos entra um slide de fundo violeta chapado com só texto — quebra o ritmo e destaca a frase. Equivale ao bloco de destaque violeta usado nos infográficos.

---

## Como decidir entre carrossel e infográfico

| O conteúdo… | Formato |
|---|---|
| tem uma tese que se desenvolve | **carrossel narrativo** (Figma) |
| é uma notícia com ângulo | **carrossel de notícias** (Figma) |
| provoca e pede comentário | **carrossel provocativo** (Figma) |
| é referência para consultar depois | **infográfico** (esta skill) |
| compara N itens lado a lado | **infográfico** — arquétipo de comparação ou equivalência |
| mostra um processo com etapas ligadas | **infográfico** — fluxo ou timeline |
| tem números que se comparam | **infográfico** — gráficos |

**Regra prática:** se o leitor vai querer **salvar para usar depois**, é infográfico. Se vai querer **comentar ou compartilhar com opinião**, é carrossel.

---

## Acesso

A biblioteca fica no Figma e exige conta com acesso ao projeto. A skill `carrossel` gera carrosséis em HTML seguindo a mesma identidade — use-a quando o Figma não estiver disponível ou quando o volume justificar automação.
