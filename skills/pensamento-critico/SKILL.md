---
name: pensamento-critico
description: >-
  Lógica, modelos mentais e pensamento crítico para decisão: estruturar o problema, escolher o
  modelo mental, nomear o viés, separar causa de correlação, análise falsificável. Traz
  pré-mortem e revisão por três leitores.
  Use para "me ajuda a decidir", "estrutura esse problema", "trade-off", "causa ou correlação?",
  "que viés é esse", "mental model", "primeiros princípios", "esse dado prova?", "o que pode dar
  errado", "critica o argumento deste documento". NÃO use para persuadir em copy
  (`marketing-psychology`), rodar experimento (`ab-testing`), revisar texto ou tom (agentes
  `revisor` e `revisor-editorial`, `copy-editing`) nem aposta grande e difícil de desfazer
  (`simulacao-de-consequencia`).
---

# Pensamento crítico — a análise que mostra o raciocínio

Sem raciocínio estruturado, dado vira anedota e ferramenta vira ritual. A análise entregue precisa **mostrar o raciocínio de forma verificável**: quem lê discorda de um passo específico, não do parágrafo inteiro.

## Estruturar antes de responder

1. **Qual é a decisão de fato?** Uma escolha entre opções concretas, com prazo.
2. **O que muda de acordo com a resposta?** Nada muda → é curiosidade, merece menos esforço.
3. **Qual é a unidade de análise?** Trocar de unidade no meio é a fonte silenciosa de conclusão errada.
4. **O que precisaria ser verdade** para cada opção ser a certa? Opinião vira hipótese testável.
5. **Como saberíamos que erramos?**
6. **Qual o custo de reverter?** Reversível e barato merece teste, não análise longa.

## Modelos mentais que mais se aplicam (no máximo dois por análise)

Primeiros princípios (fato × convenção herdada) · Inversão (o que garantiria o fracasso — protocolo em [`references/pre-mortem.md`](references/pre-mortem.md)) · Segunda ordem (e depois que funcionar?) · Custo de oportunidade · Margem de segurança (e se a estimativa estiver 50% errada?) · Círculo de competência · Lei de Goodhart · Via negativa (o que remover resolve?) · Regressão à média (pico é sinal ou sorte?) · Assimetria (downside limitado, upside grande?).

## Vieses que mais atrapalham decisão de marketing

Confirmação (escreva a hipótese contrária **antes** de olhar o dado) · Sobrevivência (procure quem tentou e falhou) · Custo afundado (decida como se começasse hoje) · Ancoragem (estime antes de ver a referência) · Disponibilidade (volte à série histórica) · Narrativa (separe medido de inferido) · Autoridade (que dado sustenta a recomendação?) · Enquadramento (apresente nas duas formas). Ao nomear um viés, **diga qual decisão ele distorceria** — sem consequência é jargão.

## Causa, correlação e o que o dado sustenta

Antes de afirmar causa: há ordem temporal clara? mecanismo plausível? o que mais mudou no período? Quando duas mudanças coincidem, relate as duas e diga que o dado não separa. Separar de verdade é experimento.

## Dois protocolos

| Situação | Protocolo |
| --- | --- |
| Vai comprometer tempo, dinheiro ou reputação em algo difícil de desfazer | [`references/pre-mortem.md`](references/pre-mortem.md) |
| Vai mandar um documento para outra pessoa | [`references/revisao-por-tres-leitores.md`](references/revisao-por-tres-leitores.md) |

## Formato da análise

```markdown
**Decisão:** · **Recomendação:**
**O que sabemos** (fatos com fonte e data) · **O que assumimos** · **O que não sabemos**
| Opção | O que precisaria ser verdade | Custo de reverter | Como saberíamos que erramos |
**Recomendação e por quê** (modelo mental nomeado) · **O que muda a recomendação**
```

"O que assumimos" é o bloco mais importante: é onde a discordância se ancora.

## Referências

| Se a pergunta é… | Abra |
| --- | --- |
| riscos por seis ângulos, cada um virado em verificação | [`references/pre-mortem.md`](references/pre-mortem.md) |
| três críticas distintas a um documento, com a pergunta que cada leitor faria | [`references/revisao-por-tres-leitores.md`](references/revisao-por-tres-leitores.md) |


## Guard-rails

Analisar e recomendar: livre. A skill não decide — devolve a recomendação com as premissas à vista. Não invente número, data ou citação para fechar um raciocínio; premissa sem fonte se declara como premissa.
