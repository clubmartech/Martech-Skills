---
name: varredura-de-gargalos
description: >-
  Dá zoom out numa operação e devolve hipóteses de gargalo, não um plano, varrendo cinco
  grupos: mercado e público, arquitetura de receita, gente e gestão, planejamento tributário e
  visão sistêmica de quem dirige, cada suspeita com o grau de evidência (medida, relatada,
  inferida, ausente). Use para "onde está o gargalo", "o que está travando o negócio", "a
  operação não cresce", "faço tudo e nada anda", "faz um diagnóstico do negócio", "mapeia os
  problemas", "a empresa está estagnada". NÃO use para priorizar as hipóteses
  (`triagem-de-restricao`), refazer a conta de canal e margem (`arquitetura-de-receita`),
  executar a correção nem auditar um site (`seo-audit`, `wp-site-audit-and-onboarding`).
---

# Varredura de gargalos — zoom out antes de zoom in

Nem todo problema é um gargalo. Uma operação pode ter dezenas de coisas que **poderiam estar melhores** ao mesmo tempo — e isso não significa que valha atacar todas.

**Gargalo é o problema que, neste momento, mais limita a capacidade da operação de produzir resultado** — o elo que determina a velocidade do sistema inteiro. Enquanto ele não se mexe, melhorar qualquer outra coisa não muda o número final, só consome energia.

Esta skill faz o **zoom out**. Ela existe porque quanto menos repertório se tem, mais difícil é olhar uma empresa inteira e perceber onde a restrição está. O mapa dos cinco grupos amplia o campo de visão e faz aparecer o problema que hoje é invisível.

## O que esta skill devolve — e o que ela nunca devolve

| Devolve | Nunca devolve |
| --- | --- |
| Uma **lista de suspeitas**, agrupada pelos cinco grupos | Um plano de ação |
| O **grau de evidência** de cada uma | Uma lista de tarefas ou de correções |
| A pergunta do mapa que a levantou | Um veredito de qual é o gargalo |
| O que precisaria ser medido para confirmar | Prioridade, esforço ou prazo |

**Se a saída virar plano de ação, a skill fez a coisa errada.** Priorizar é o trabalho de `triagem-de-restricao`, e ela só funciona se receber hipóteses honestas, não conclusões disfarçadas.

O motivo é prático: uma lista de tarefas convida a sair corrigindo item por item, que é exatamente o comportamento que dispersa energia. A lista de suspeitas obriga a escolher.

## Antes de varrer

1. **Pergunte qual é o resultado que não está vindo.** "Faturamento parado em X há N meses", "vendo mas não sobra caixa", "tráfego cresce e venda não". Sem o resultado nomeado, não existe "limitar o resultado" — e a varredura vira cardápio de problemas.
2. **Pergunte o período e o tamanho.** Receita, número de pessoas, produtos, canais ativos. Uma restrição de operação de R$ 50 mil/mês não é a mesma de R$ 5 milhões.
3. **Leia o que já se sabe.** Registro de decisões passadas, relatórios anteriores, painéis em uso. Se não existir nenhum, siga sem — e declare a limitação.

## Como varrer

Percorra os cinco grupos do mapa, um por vez, e para cada bloco pergunte o que ninguém costuma perguntar sozinho. A divisão em cinco grupos se inspira no mapa apresentado por Priscila Zillo Sobral na FIRE 2026; as perguntas desta skill são do Club Martech.

| # | Grupo | O que costuma esconder |
| --- | --- | --- |
| 1 | Nicho de mercado e entendimento do público | teto de mercado, demanda fraca, ICP estreito demais, comunicação construída do que se quer falar |
| 2 | Arquitetura de receita | produto, marketing, vendas e a **integração** entre eles — onde mora o erro mais caro |
| 3 | Gente e método de gestão | dependência do dono, decisão por sensação, reunião que não vira acompanhamento |
| 4 | Planejamento tributário | regime que não acompanhou o crescimento, margem que some depois do imposto |
| 5 | Visão sistêmica de quem dirige | otimizar peça isolada, confundir causa com sintoma, não conseguir escolher |

As perguntas são para **ampliar o campo de visão**, não para virar checklist de correção. Um item marcado é uma suspeita levantada, não um problema confirmado.

## Grau de evidência — a coluna que impede o diagnóstico de virar palpite

Toda hipótese sai classificada. Sem isso, percepção e medição se misturam e a conversa seguinte discute a coisa errada.

| Grau | O que significa | Exemplo |
| --- | --- | --- |
| **Medida** | existe número, com fonte e data | "conversão da etapa de checkout é 1,8% (GA4, últimos 90 dias)" |
| **Relatada** | alguém da operação afirma, sem número | "o comercial diz que a maioria some depois da proposta" |
| **Inferida** | dedução a partir de outro sinal | "tráfego cresceu 40% e receita ficou igual → provável perda entre etapas" |
| **Ausente** | a pergunta do mapa não pôde ser respondida | "ninguém sabe qual percentual dos clientes implementa" |

**"Ausente" não é hipótese fraca — costuma ser o achado mais importante.** Não saber a conversão por etapa é, em si, um gargalo de gestão.

Quem transforma hipótese "relatada" ou "inferida" em fato é `exigencia-de-evidencia`.

## Formato da saída

```markdown
## Resultado que não está vindo
<a frase do usuário, com número e período>

## Hipóteses levantadas

### Grupo N — <nome do grupo>
| # | Suspeita | Pergunta do mapa que a levantou | Evidência | O que confirmaria |
|---|---|---|---|---|
| 1 | <o que pode estar limitando> | <a pergunta> | medida/relatada/inferida/ausente | <o número ou a conversa que resolve> |

## O que não deu para avaliar
<Grupos ou blocos sem informação suficiente — e o que falta para avaliá-los.>

## Onde o mapa não olha
<Riscos fora dos cinco grupos: jurídico, sócio, saúde de quem dirige, dependência de plataforma.>
```

Encerre sempre com a frase que passa o bastão:

> Isto é uma lista de suspeitas, não um diagnóstico. O próximo passo é a triagem: das N hipóteses, quais realmente limitam o resultado?

## Calibragem

**Não force os cinco grupos.** Operação sem time não rende o bloco de liderança; MEI não rende planejamento tributário societário. Grupo sem suspeita real se declara vazio.

**Não confunda volume com qualidade.** Trinta suspeitas rasas são piores que oito específicas. Suspeita boa cita o número, a etapa ou a pessoa.

**Não conclua dentro da varredura.** A tentação é escrever "o gargalo é o comercial" na terceira linha e ler o resto procurando confirmação — viés de confirmação puro (nomeie o viés com `pensamento-critico`).

**Sintoma não é gargalo.** "Vendas caíram" é resultado. O gargalo é o que fez cair. Se a suspeita é o próprio número que se quer mexer, ela ainda não é hipótese.


## A cadeia

| Etapa | Skill |
| --- | --- |
| 1. Levantar suspeitas (aqui) | `varredura-de-gargalos` |
| 2. Separar restrição de melhoria | `triagem-de-restricao` |
| 3. Exigir o dado antes de aceitar | `exigencia-de-evidencia` |
| 4. Checar o efeito da decisão nas outras áreas | `simulacao-de-consequencia` |
| 5. Se a suspeita é de receita, aprofundar | `arquitetura-de-receita` |
| 6. Transformar decisão em acompanhamento | `operacoes-marketing` (cadência e reincidência) |
| 7. Reabrir quando o gargalo for resolvido | `reavaliacao-da-restricao` |


## Guard-rails

Diagnosticar e recomendar: livre. **Não invente número da operação do usuário** — hipótese sem dado é "relatada" ou "inferida", e se declara assim. Nada daqui é recomendação de investimento, contábil ou jurídica: o grupo 4 levanta perguntas para levar ao contador, não substitui um.
