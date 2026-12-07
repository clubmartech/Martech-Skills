---
name: sintese-de-pesquisa
description: >-
  Lê um volume grande de material qualitativo de uma vez — entrevistas, transcrições, comentários,
  mensagens, respostas de formulário, tickets, notas de call — e devolve os temas com a fonte
  exata de cada afirmação (arquivo + trecho), a frequência, as contradições entre fontes e o que o
  material não responde. Use para "sintetiza esses comentários", "lê essas entrevistas", "o que
  sai desses tickets", "acha padrões nesse material", "agrupa esses feedbacks". NÃO use para nota
  de sentimento, roteiro de entrevista de discovery (`pesquisa-com-cliente`), coletar voz do
  cliente fora do material dado (`customer-research`), consultar acervo (`acervo-do-curso`) nem
  número em BI (`dados-e-metricas`).
---

# Síntese de pesquisa — ler muito, afirmar pouco, provar tudo

Ler doze transcrições, trezentos comentários ou um export de formulário é trabalho de leitura. O trabalho de decisão é escolher o que fazer com o que está lá.

Esta skill faz a leitura e devolve os temas. O que a torna confiável — e o que separa uma síntese útil de um texto plausível — é que **toda afirmação carrega a fonte**.

## O princípio inegociável

Síntese sem rastro é opinião com aparência de dado. Se não dá para voltar ao trecho original, não dá para defender a conclusão.

Portanto: **cada tema, cada número e cada citação vem com o arquivo e o trecho de onde saiu.** Afirmação sem fonte não entra, ou entra marcada explicitamente como hipótese.

É a diferença entre chegar com *"as pessoas acham o módulo de dados difícil"* e chegar com *"4 de 11 respostas citaram esse módulo como o mais difícil; duas usaram a palavra 'travei' (R3, R7)"*.

Essa é também a regra que **contradiz de propósito** a análise de sentimento em escala, que atribui nota de −1 a +1. Aqui não se converte sentimento em número. Se o usuário quiser o score, use a skill de análise de sentimento — é plugin opcional, instalado por máquina; se não estiver disponível, diga isso em vez de improvisar uma nota — e avise que o score é modelado, não medido.

## Como conduzir

1. **Pergunte qual decisão depende disso.** "Lê tudo e me conta" produz resumo; "decidir se o próximo conteúdo é sobre A ou sobre B" produz recorte útil. Se o usuário não souber, ajude a formular duas ou três perguntas concretas **antes** de abrir qualquer arquivo.
2. **Liste o material e confirme.** Diga quantos arquivos encontrou e quais. Se algum estiver vazio, ilegível ou truncado, avise **antes** — não sintetize fingindo que leu.
3. **Leia tudo antes de concluir.** A tentação é formar a tese no terceiro arquivo e usar o resto para confirmá-la. É viés de confirmação operando.
4. **Agrupe por tema, não por arquivo.** O valor está em ver o mesmo problema aparecer em fontes que não se conhecem.
5. **Conte.** "Apareceu em 6 de 12" diz mais que "apareceu com frequência" — e é honesto sobre a base.

## Formato da saída

```markdown
## O que você perguntou
<a pergunta que orientou a leitura>

## Material lido
<N arquivos: liste, com o estado de cada fonte (ok, vazio, parcial, falhou). Marque o que estava ilegível, truncado ou fora de escopo.>

## Temas

### <Nome do tema> — apareceu em <N> de <total>
<O que é, em duas ou três frases.>

Evidência:
- "<citação literal>" — <arquivo>, <linha, minuto ou frase numerada>
- "<citação literal>" — <arquivo>, <linha, minuto ou frase numerada>

O que isso sugere: <sua leitura, rotulada como leitura>

## O que apareceu uma vez só
<Sinais fracos. Podem ser ruído, podem ser o começo de algo. Liste sem inflar.>

## Contradições
<Onde as fontes discordam entre si.>

## O que este material NÃO responde
<As lacunas: o que exigiria nova pesquisa.>
```

As duas últimas seções são as que dão credibilidade. Análise que só encontra concordância e não admite lacuna quase sempre foi feita procurando confirmação.

## Cuidados

**Separe o que a fonte disse do que você concluiu.** Citação é fato; "o que isso sugere" é leitura, e precisa estar rotulada.

**Não transforme sentimento em número.** "Vários acharam confuso" não vira "60% de insatisfação".

**Amostra pequena não vira percentual.** 3 de 7 não é "43%" — diga a base.

**Preserve o desconfortável.** Se o material contradiz uma decisão já registrada, isso vai na síntese — é justamente para isso que se lê pesquisa. Corrigir o registro é outro trabalho, não se faz no meio da síntese.

**Anonimize.** Nome real, e-mail, telefone e print com dado de produção não entram na saída — use "R1", "R2", "Participante 3".

**Arquivo sem quebra de linha** (transcrição corrida, export em uma linha só): numere as frases numa cópia de trabalho e cite `arquivo:frase` (ex.: `A02:016`). Diga em "Material lido" como dividiu — por pontuação final, por exemplo — e onde está a cópia numerada, para qualquer pessoa reproduzir a citação. Com legenda ou timestamp disponível, prefira o minuto.

**Cheque a completude da fonte antes de concluir ausência.** Material truncado, gravação cortada ou base que cobre só parte do período não autorizam a frase "não falam sobre isso". Toda conclusão de lacuna declara o recorte em que ela vale.

**Vazio não é falha.** Fonte que não respondeu (403, login, limite de taxa, timeout) não está "sem achados": registre o impedimento e não escreva "nada encontrado". Fato sustentado por uma só fonte independente, ou só por fonte secundária, sem data ou sem número verificável, leva etiqueta (`fonte única`, `evidência fraca`) e não vira manchete nem número destacado sem aviso. Estados, etiquetas e campos de registro: [`references/estado-da-fonte.md`](references/estado-da-fonte.md).

**Trecho não é corpo.** Resumo de busca, manchete, página sem texto, contagem de comentários e lista de legendas provam que o conteúdo existe, não o que ele diz. Diga qual camada leu; o que só se apoia em trecho leva `evidência fraca` ([tabela](references/estado-da-fonte.md#trecho-não-é-corpo)). Como chegar ao corpo em cada plataforma (YouTube, Reddit, X, LinkedIn, GitHub, podcast) por via permitida, e em que ordem: [`references/leitura-por-plataforma.md`](references/leitura-por-plataforma.md).

## Quando o acervo tiver particularidades

Os tipos de material e o cuidado de cada um estão em [`references/onde-o-material-costuma-estar.md`](references/onde-o-material-costuma-estar.md). Mantenha numa nota própria do seu projeto os caminhos, os arquivos sabidamente incompletos e as ressalvas do acervo em uso — e leia antes de varrer.


## Guard-rails

Ler e sintetizar: livre. **Nome de plataforma ou link identifica a fonte, não autoriza instalar ferramenta, fazer login, criar app ou chave nem mudar configuração**: diga o que falta, entregue o que foi lido em público e marque a fonte `parcial` ou `falhou`. **Não invente citação, número ou nome de arquivo** para fechar um tema — se a evidência não existe, o tema não existe. Publicar, enviar ou arquivar o resultado é ação externa: pergunte antes. Dado pessoal segue a régua de privacidade do projeto.
