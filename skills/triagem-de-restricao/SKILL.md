---
name: triagem-de-restricao
description: >-
  Pega uma lista de problemas ou hipóteses e separa restrição de melhoria com duas perguntas: isso
  limita o resultado ou só poderia estar melhor? e, resolvido, o resultado global muda de forma
  relevante? Devolve uma restrição candidata, o que fica parado e o porquê de cada corte. Use para
  "qual desses é o mais importante", "tenho vinte problemas", "o que atacar
  primeiro", "isso é prioridade?", "vale resolver isso agora", ou logo após uma varredura de
  gargalos. NÃO use para escolher skill ou fluxo ("por onde eu começo" genérico,
  `roteador-de-skills`), levantar os problemas (`varredura-de-gargalos`), pontuar backlog
  (`prioritization-frameworks`) nem montar cronograma (`operacoes-marketing`).
---

# Triagem de restrição — a skill que mata iniciativa boa

Esta é a etapa que mais protege um projeto, porque é a única que **mata iniciativa boa**.

Quase todo problema levantado numa varredura é real. Quase todo um é resolvível. E é exatamente por isso que a lista inteira é perigosa: energia distribuída em vinte melhorias reais produz menos resultado do que energia concentrada na única que hoje limita o sistema.

Restrição e melhoria parecem a mesma coisa vistas de perto. Só se separam com as duas perguntas.

## As duas perguntas

Toda hipótese passa por elas, nesta ordem:

> **1. Isso está realmente limitando meu resultado ou apenas poderia estar melhor?**
>
> **2. Se eu resolvesse isso, o resultado global da empresa mudaria de maneira relevante?**

| Pergunta 1 | Pergunta 2 | Classificação | O que fazer |
| --- | --- | --- | --- |
| limita | muda o global | **Restrição candidata** | vai para evidência e depois para execução |
| limita | não muda o global | **Restrição local** | está limitando uma área que não é a restrição do sistema — otimizá-la não move o ponteiro |
| poderia estar melhor | mudaria muito | **Alavanca guardada** | não é gargalo hoje; vira candidata quando o gargalo atual sair |
| poderia estar melhor | não mudaria | **Melhoria** | parado, com data para reavaliar |

**"Restrição local" é a categoria que mais engana.** É o problema verdadeiro, na área barulhenta, que consome o time inteiro e não muda o número — melhorar o tempo de resposta do suporte numa operação cujo gargalo é volume de demanda, por exemplo.

**Quando a hipótese não cabe nas quatro casas.** Em operação pouco medida, três etiquetas aparecem com frequência. Declare-as como tal, sem forçar a tabela:

| Etiqueta | Quando | O que fazer |
| --- | --- | --- |
| **Não classificável sem dado** | nenhuma das duas perguntas tem resposta | vai para `exigencia-de-evidencia`; se disputa com a candidata, entra em "O que impede de cravar" |
| **Risco** | não limita o resultado hoje, mas ameaça a operação (dependência de plataforma, segurança, jurídico) | sai da triagem e segue a regra própria; não compete com a restrição |
| **Condição de contorno** | limita tudo e não muda no horizonte da decisão (tamanho do time, por exemplo) | não é candidata; a restrição escolhida precisa caber nela |

## Como aplicar cada pergunta sem enganar a si mesmo

**Pergunta 1 — o teste da capacidade.** Pergunte: *se este problema desaparecesse hoje à noite, a operação conseguiria produzir mais resultado amanhã?* Se a resposta é "não, porque outra coisa trava antes", não é a restrição — é fila atrás do gargalo.

Um sinal forte: **o gargalo é onde o trabalho se acumula.** Leads parados sem contato, propostas sem resposta, clientes esperando entrega, conteúdo pronto sem publicar. Onde há fila, há restrição; onde há ociosidade, não há.

**Pergunta 2 — o teste da ordem de grandeza.** Exija um número, mesmo grosseiro: *se isso for resolvido, quanto muda?* Não precisa ser exato; precisa ser de ordem de grandeza certa. "Aumentaria a conversão do checkout de 1,8% para 3% ≈ +R$ X/mês" é resposta. "Melhoraria muito a experiência" não é.

Se ninguém consegue estimar a ordem de grandeza, a hipótese ainda não foi medida — e o caminho é `exigencia-de-evidencia`, não a decisão.

## Regras que evitam os erros clássicos

**Uma restrição por vez.** Se a saída tem três restrições candidatas, a triagem não terminou. Volte à pergunta 2 e ordene por ordem de grandeza. "Duas coisas igualmente críticas" quase sempre significa que falta dado para separá-las.

**O barulho não é evidência.** O problema mais reclamado costuma ser o mais visível, não o mais limitante. Reclamação alta e impacto baixo é o padrão mais comum de desperdício de energia.

**Melhoria barata não vira restrição por ser barata.** Facilidade de execução não entra nas duas perguntas. Isso é priorização de backlog (`prioritization-frameworks`, com RICE/ICE) — e vem **depois**, dentro da restrição escolhida, não no lugar da triagem.

**Explorar antes de elevar.** Antes de investir na restrição, pergunte o que dá para tirar dela sem gastar: parar de desperdiçar a capacidade que já existe costuma render mais rápido que ampliar capacidade. É o passo 2 da Teoria das Restrições.

**O que fica parado, fica declarado.** Melhoria cortada sem registro volta pela porta dos fundos em duas semanas. Cada corte sai com o motivo e uma data de reavaliação. Registre num lugar fixo do projeto (registro de decisões, backlog), que todo mundo consulta.

## Formato da saída

```markdown
## Restrição candidata
**<nome do problema>** — <uma frase>
Por que limita: <resposta à pergunta 1, com o sinal de fila que a sustenta>
Quanto muda: <resposta à pergunta 2, em ordem de grandeza, com a conta à vista>
Grau de evidência: medida / relatada / inferida / ausente

## Classificação de tudo que entrou

| Hipótese | Limita? | Muda o global? | Classificação | Motivo do corte |
|---|---|---|---|---|

## O que fica parado de propósito
<As melhorias e restrições locais, com data para reavaliar.>

## O que impede de cravar
<Se a restrição candidata é "relatada" ou "inferida": qual dado falta e onde buscá-lo.>
```

Quando a evidência da candidata não for **medida**, encerre assim:

> Esta é a candidata mais forte, não a conclusão. Antes de mover o time, o passo é levantar <o dado>.

## Guard-rails

Classificar e recomendar: livre. **Não decida pelo usuário** — a triagem entrega a candidata com as duas respostas à vista; a escolha é dele. Não invente a ordem de grandeza da pergunta 2: sem número, declare que falta.
