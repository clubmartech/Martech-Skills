---
name: exigencia-de-evidencia
description: >-
  Recusa aceitar um gargalo enquanto for percepção: pergunta "qual dado sustenta isso?" e devolve
  a lista exata dos números a levantar (conversão por etapa, margem por produto, CAC × LTV,
  ocupação comercial), onde buscar cada um e o que fazer enquanto não existem. Use quando o
  usuário afirmar diagnóstico sem número ("o problema é o comercial", "falta tráfego", "o mercado
  está ruim", "acho que o gargalo é…") ou pedir "que números eu preciso", "como comprovo
  isso". NÃO use para executar a consulta (`dados-e-metricas`), ler material qualitativo
  (`sintese-de-pesquisa`) nem estruturar decisão, viés ou causa × correlação
  (`pensamento-critico`).
---

# Exigência de evidência — o gate antes do diagnóstico

Existe uma pergunta no mapa da restrição que, sozinha, derruba a maior parte dos diagnósticos:

> **Existe evidência concreta para sustentar essa conclusão ou ela nasceu principalmente de percepção?**

Percepção não é inútil — é de onde vêm as boas hipóteses. O problema é o que acontece quando ela é tratada como fato: o time é mobilizado, o orçamento é realocado e meses depois se descobre que o gargalo era outro. O custo do diagnóstico errado não é o erro; é o tempo em que a restrição verdadeira continuou intocada.

Esta skill é um **gate**. Ela não ajuda a achar o dado — ela **recusa o diagnóstico** enquanto o dado não existir, e diz exatamente qual é.

## Como operar o gate

1. **Isole a afirmação.** Escreva a frase do usuário como ela é: "o gargalo é o comercial". Não a reformule com generosidade.
2. **Pergunte o que a sustenta.** Três respostas possíveis, e só a primeira passa:

 | Resposta | Status |
 | --- | --- |
 | "este número, desta fonte, deste período" | **passa** — vira fato, com data |
 | "o time relata / o cliente comentou / eu percebi" | **hipótese** — vira item da lista de levantamento |
 | "é óbvio / sempre foi assim / todo mundo sabe" | **não passa** — nem hipótese; é convenção herdada |

3. **Nomeie os números que faltam.** Use a tabela do próximo bloco: cada tipo de afirmação tem um conjunto mínimo de números que a confirma ou derruba.
4. **Diga o que fazer enquanto o dado não existe.** Nunca "espere". Ou existe um levantamento manual de uma semana, ou existe um teste barato, ou a decisão é assumidamente sob incerteza — e isso se declara.

## Os números mínimos por tipo de afirmação

| A afirmação é sobre… | Números mínimos | Onde costuma estar |
| --- | --- | --- |
| **Funil / vendas** | conversão etapa a etapa (visita → lead → oportunidade → proposta → venda), volume absoluto em cada etapa, tempo médio entre etapas, taxa de no-show, taxa de follow-up feito | CRM, GA4, planilha do comercial |
| **Aquisição** | CAC por canal, volume de leads por canal, conversão de lead por canal (não só custo por lead), participação de cada canal na receita | plataforma de mídia + CRM cruzados |
| **Economia da operação** | ticket médio, margem de contribuição por produto, LTV, relação LTV ÷ CAC, payback de CAC em meses, taxa de refund, inadimplência do parcelado, comissão e taxa de plataforma | financeiro + gateway/plataforma |
| **Produto / entrega** | percentual de clientes que implementa, taxa de conclusão, retenção, recompra, renovação, NPS com base declarada | plataforma de curso, suporte, pesquisa |
| **Capacidade comercial** | oportunidades por vendedor por período, ocupação (oportunidades trabalhadas ÷ capacidade), conversão por vendedor, dispersão entre o melhor e o pior | CRM |
| **Capacidade de entrega** | clientes por pessoa de entrega, fila de espera, prazo real × prometido | operação |
| **Gente e gestão** | decisões pendentes de aprovação do dono, problemas reincidentes por N reuniões, planejado × realizado | ata, quadro de acompanhamento |
| **Tributário** | carga efetiva por linha de receita (% sobre faturamento), margem antes e depois de imposto | contador — leve a pergunta, não conclua |
| **Mercado** | volume de busca da categoria, tamanho da base endereçável, preço praticado pelos concorrentes | pesquisa de palavra-chave, desk research |

A coluna "Onde costuma estar" é genérica. Mantenha no seu projeto um mapa com as fontes reais de cada linha — e as que não existem, que já são achado.

Três relações que resolvem a maior parte das discussões:

- **LTV ÷ CAC** — a heurística de 3:1 é ponto de partida, não lei. Ela não vale sem **payback de CAC**: 3:1 com payback de 14 meses quebra o caixa de quem não tem capital de giro. Para curso e infoproduto, o CAC precisa se pagar **na primeira compra** ou existir uma segunda compra desenhada e medida.
- **Receita bruta − taxa de plataforma − comissão − refund − inadimplência − imposto − mídia** — a única conta que diz se a campanha funciona. Campanha com ROAS bonito que não sobrevive a essa subtração é o erro mais caro do mercado digital, e tem skill própria: `arquitetura-de-receita`.
- **Ocupação do time comercial** — sem ela não se sabe se o gargalo é falta de lead ou excesso: os dois produzem "vendas abaixo da meta" e pedem ações opostas.

## Regras

**Número sem fonte e sem data não é número.** "Nossa conversão é 2%" precisa virar "2,1% — GA4, jul–set/2026, sessão → lead". Quem não consegue apontar a fonte está citando memória.

**Média esconde o gargalo.** Conversão média do funil não diz em qual passagem se perde. Margem média não diz qual produto dá prejuízo. Sempre peça a abertura.

**Dado que ninguém coleta é achado, não é desculpa.** "Não temos essa informação" é, com frequência, o gargalo em si — é gestão decidindo por sensação. Registre como achado da varredura, não como bloqueio da análise.

**Não aceite a correlação como causa.** Duas mudanças no mesmo período não se separam pelo dado observacional. Método na skill `pensamento-critico`; para separar de verdade, é experimento (`ab-testing`, `incrementality-testing`).

**Amostra pequena não vira percentual.** 3 de 7 clientes não é "43%". Diga a base.

## Formato da saída

```markdown
## A afirmação
"<a frase, como foi dita>"

## O que a sustenta hoje
<Fato com fonte / relato / convenção. Seja literal.>

## Veredito
**Aceita como fato** | **Aceita como hipótese** | **Recusada até que haja dado**

## O que precisa ser levantado

| # | Número | Por que ele decide | Onde buscar | Esforço |
|---|---|---|---|---|

## O que dá para fazer antes do dado existir
<Levantamento manual de uma semana, teste barato, ou decisão declaradamente sob incerteza — com o que se aceita perder se estiver errado.>

## Se o dado vier e contrariar
<A hipótese alternativa que passa a ser a mais provável.>
```

A última seção é o que torna a exigência honesta: quem não consegue dizer o que faria se o dado contrariasse não está testando uma hipótese, está procurando confirmação.

## Guard-rails

Exigir e recomendar: livre. **Não preencha o número que falta com estimativa de mercado apresentada como dado do usuário** — benchmark externo se declara como benchmark, com fonte. Dado de aluno e de cliente segue a régua da skill `governanca-e-privacidade`. Pergunta tributária vai ao contador.
