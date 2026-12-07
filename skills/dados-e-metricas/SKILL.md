---
name: dados-e-metricas
description: >-
  Dados, métricas e performance: consultar o que já existe (views, queries, painéis) antes de
  construir de novo, GA4 e GTM, atribuição e por que os números não batem, as quatro camadas de
  análise, métrica que não vira vaidade, relatório com janela, base e incerteza. Use para
  "quantos", "qual o número", "KPI", "dashboard", "BigQuery", "GA4", "GTM", "conversão",
  "atribuição", "de onde vem o tráfego", "os números não batem", "cohort", "SQL", "análise
  preditiva". NÃO use para Search Console e keyword (`seo-e-geo`), processo do funil
  (`operacoes-marketing`) nem governança do dado (`governanca-e-privacidade`).
---

# Dados e métricas — o que já existe antes de construir de novo

O erro clássico não é falta de dado: é construir a terceira versão do mesmo número. **Antes de escrever SQL novo, procure a view que já responde. Antes de criar métrica nova, veja se ela já está na série diária.**

## Regras de consulta

- Query em data warehouse **custa por byte lido**: filtre a partição de data e use `LIMIT` na exploração. `SELECT *` numa tabela de eventos é a forma mais rápida de gastar sem aprender.
- Autentique com a **sua** conta. Credencial de serviço encontrada no acervo é segredo exposto: não leia, não copie, não use.
- Containers e exports de terceiros que estejam no acervo por precaução **não** são a configuração própria — confira antes de citar.

## Atribuição — três verdades que evitam discussão inútil

1. **Divergência entre analytics e plataforma de anúncio é esperada**, não bug: janela, modelo, fuso e definição de sessão diferem. Reconcilie a **tendência**, não o valor absoluto.
2. **Atribuição descreve correlação de caminho, não causa.** Para causa, é experimento.
3. Canais de mensagem chegam como direto ou referral quebrado — toda leitura de canal precisa dizer isso.

## As quatro camadas

| Camada | Pergunta | Cuidado |
| --- | --- | --- |
| Descritiva | o que aconteceu? | série agregada, janela declarada |
| Diagnóstica | por que aconteceu? | segmentação; duas mudanças na mesma janela não se separam pelo dado |
| Preditiva | o que tende a acontecer? | em faixa, com o que não sustenta — [`references/analise-preditiva.md`](references/analise-preditiva.md) |
| Prescritiva | o que fazer? | é decisão, não dado — skill `pensamento-critico` |

## Escolher a métrica certa

- **Métrica sem dono e sem decisão associada não entra no relatório.** Se ninguém muda de comportamento com o número, é ornamento.
- **Lei de Goodhart:** impressão, número de posts e palavras publicadas viram alvo e param de medir qualidade.
- **Toda comparação declara janela e base.** "Subiu 40%" sem base é propaganda.
- **Diga a incerteza.** Amostra pequena, mês parcial e sazonalidade se declaram.

## KPIs de um painel

Antes de desenhar, escolha o que entra:

1. Liste as métricas que o público acompanha (umas 20).
2. Corte as que ele não consegue mudar: sobra o que é acionável.
3. Agrupe em 3 a 5 temas (receita, base, aquisição, operação).
4. Fique com 1 a 3 por tema e escreva cálculo, fonte, janela e dono de cada uma.

Quantos cabem: diretoria 3 a 5 · gestão e operação 8 a 12 · análise sem limite fixo, em drill-down. Painel ao vivo lê uma tabela pré-agregada por rotina agendada, nunca a consulta pesada a cada atualização. O desenho da tela (forma de cada número, layout, cor, estados, conferência por print) é da `dashboard-design`.

## Formato do relatório

```markdown
**Pergunta:** <a decisão que este dado serve>
**Resposta curta:** <uma frase com o número>

| Métrica | Valor | Janela | Fonte | Comparação |

**Como foi medido** — view/query, filtros, o que ficou de fora
**O que o dado não diz** — obrigatório
**Recomendação** — e o que a mudaria
```

Número em tabela ou linha própria, nunca só em prosa. Não declare "confirmado" sem ter rodado a query ou aberto o relatório nesta sessão.

## Referências

| Se a pergunta é… | Abra |
| --- | --- |
| previsão, projeção, tendência, "é crescimento ou ruído" | [`references/analise-preditiva.md`](references/analise-preditiva.md) |

## Pesquisa externa e percurso de decisão

Associe cada indicador à decisão apoiada. Separe dado interno, pesquisa externa e hipótese; preserve período, geografia, população, denominador, método e limite. Alcance publicitário, membros e usuários ativos não são comparáveis diretamente. Analise também passagens entre aquisição, compra, ativação e entrega quando houver dados; evento técnico não prova receita ou recebimento.


## Guard-rails

Consultar, ler view e montar relatório: livre. Criar/alterar view, tabela ou scheduled query, mexer em tag ou analytics de produção, exportar dado para fora: pergunte antes. Não envie dado com identificador pessoal para ferramenta externa.
