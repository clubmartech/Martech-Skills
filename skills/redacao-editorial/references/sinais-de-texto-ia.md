# Sinais de texto de IA — catálogo em português

Catálogo de padrões que aparecem em texto gerado por IA, adaptado para português do Brasil a partir
de *Wikipedia:Signs of AI writing* (en.wikipedia.org, CC BY-SA 4.0). A adaptação é nossa: os
exemplos são novos, escritos para o acervo do Club Martech, e os padrões estão em português.
Quem usar este arquivo em outro lugar mantém a atribuição e a mesma licença.

Usado em dois momentos: **ao escrever** (evitar o padrão na primeira versão) e **ao revisar**
(o agente `revisor-editorial`, passo 3b, cita a seção e o trecho; não reescreve o texto inteiro).

---

## Antes de usar o catálogo

- **É descritivo, não prescritivo.** Cada item é um sinal, não uma regra de estilo. Um padrão aparecer
  não prova que a IA escreveu, e um texto limpo não prova que não escreveu.
- **Sinal não é o problema.** O problema real é o texto genérico: fato específico trocado por frase que
  serviria em qualquer empresa. Trocar palavra não resolve. Se a frase é portátil, a correção é um fato,
  uma fonte ou um caso, ou cortar a frase. Nunca invente o fato para ficar específico. Sem dado no
  briefing, marque `[NECESSITA FONTE]` ou corte.
- **Detector automático não decide sozinho.** Ferramentas de detecção erram. Humanos também erram: a
  avaliação de quem lê é pouco melhor que o acaso. Use o catálogo para apontar trechos, não para
  condenar autor.
- **Lista de palavras é datada.** Os termos que a IA mais repete mudam a cada versão de modelo. Leia
  cada palavra em contexto. Uma ocorrência isolada, num texto bem escrito, não é sinal.
- **Não escreva para parecer humano.** Erro de propósito, gíria forçada e informalidade artificial são
  piores que o padrão que tentam esconder. Ver a seção 6 para o que tende a aparecer em texto humano.

---

## 1. Conteúdo: ênfase inflada e generalidade

A IA tende à média: troca o fato raro e específico por uma frase positiva e comum. Quando o texto
fala de algo pequeno e manda o leitor perceber que é importante, o sinal está aí.

**1.1 Inflação de importância.** Frases que declaram relevância em vez de mostrar o que aconteceu.
- Ex.: "A criação da empresa marcou um momento decisivo para o setor de varejo."
- Ex.: "O lançamento representou uma virada na estratégia de crescimento da marca."
- Correção: dizer o fato. "A empresa abriu a primeira loja física em 2019."

**1.2 Ligação a tendências amplas.** Um fato pequeno apresentado como parte de um movimento maior, sem
dado que sustente a ligação.
- Ex.: "A iniciativa faz parte de um movimento mais amplo de transformação digital."
- Correção: cortar, ou mostrar a ligação com número ou caso.

**1.3 Influência em debates.** Afirmar que algo "gerou debate", "moldou discussões" ou "levantou
questões sobre" sem citar quem debateu.
- Ex.: "O recurso gerou debates sobre privacidade e consentimento."
- Correção: nomear o debate e a fonte, ou cortar.

**1.4 Notoriedade pelo lado da cobertura.** Listar veículos e tipos de fonte para provar que o assunto
importa, em vez de dizer o que a fonte diz.
- Ex.: "Foi destaque em Exame, Valor e outros veículos de negócios."
- Correção: "A Exame publicou, em março, que…" — o conteúdo da fonte, não a lista de nomes.

**1.5 Presença online como argumento.** "Mantém uma presença ativa nas redes", "tem forte presença
digital". Em texto de marca, vira enfeite.
- Correção: cortar, ou dizer o número e a plataforma que importam para o leitor.

**1.6 Análise superficial no gerúndio.** Oração final que comenta o próprio fato: "…, destacando o
compromisso com a qualidade", "…, reforçando a importância do tema", "…, evidenciando a relevância".
- Correção: cortar o gerúndio ou trocar pelo fato que ele insinua. O revisor usa o mesmo nome
  ("Gerúndio de análise rasa") no seu catálogo.

**1.7 Conexão vaga.** "Associado a", "ligado a", "em conexão com", "relacionado a" usados no lugar de
uma relação concreta que pode ser dita direto.
- Ex.: "Em 2017, fontes apontam Maria Silva como associada à liderança da empresa."
- Correção: "Em 2017, Maria Silva era CEO da empresa." Se a relação não é concreta, não a escreva.

**1.8 Atribuição vaga.** "Especialistas apontam", "estudos mostram", "muitos defendem", "é amplamente
considerado", "o mercado entende". Também exagera o número de fontes: uma fonte vira "várias".
- Correção: nomear a fonte, com data. Sem fonte, cortar a afirmação ou marcar `[NECESSITA FONTE]`.
  Sem o nome, não existe fonte; "não há nome" é um sinal.

**1.9 Conclusão-esquema sobre desafios.** "Apesar do crescimento, o setor enfrenta desafios como X e Y.
O futuro promete novas oportunidades." Fórmula, não análise.
- Correção: cortar a fórmula. Se o desafio é real, descreva-o com dado e o que a empresa faz. Não é
  sinal falar de desafios; é sinal a estrutura pronta.

**1.10 Seção de título formulaico.** Títulos no molde "X e Y" de catálogo de enciclopédia: "Prêmios e
reconhecimento", "Legado e impacto", "Desafios e perspectivas". Frequente em texto gerado; comum,
mas não exclusivo, em texto humano.
- Correção: título que diz o assunto da seção, na voz do acervo.

---

## 2. Linguagem: vocabulário, sintaxe e frases-molde

**2.1 Vocabulário em excesso (em português).** Palavras que aparecem muito mais em texto gerado do que
na média de textos humanos do mesmo gênero. Ler em contexto; uma ocorrência isolada não é sinal.
- Verbos de ênfase: destacar, ressaltar, enfatizar, evidenciar, reforçar, refletir, consolidar,
  fomentar, impulsionar, potencializar, alavancar, fortalecer (quando usados como ênfase).
- Adjetivos de peso: crucial, fundamental, essencial (quando vazio), pivotal, vibrante, duradouro,
  intrincado, meticuloso, robusto, dinâmico, multifacetado, abrangente, notável, singular.
- Substantivos de moldura: panorama, cenário, paisagem (figurado), tapeçaria, cerne, pilar, ecossistema,
  jornada, sinergia, horizonte, marco.
- Verbos de ação de tom solene: mergulhar, desvendar, navegar (figurado), abraçar, moldar, cultivar.
- Correção: a palavra mais simples que diz o mesmo, ou o fato no lugar do adjetivo.

**2.2 Cópula evitada.** Trocar "é" e "tem" por "serve como", "funciona como", "constitui", "representa",
"conta com", "apresenta-se como", "possui". Quando um "é" resolve, o padrão aparece.
- Ex.: "A plataforma serve como um hub centralizado para a gestão de campanhas."
- Correção: "A plataforma centraliza a gestão de campanhas." Ou "A plataforma é o…".
- Atenção: "refere-se a" no início de verbete ou definição, usado no lugar de "é", é o mesmo sinal.

**2.3 Paralelismo negativo.** Construir a frase pela negação de um erro que ninguém cometeu.
- "Não é só X, é Y." / "Não se trata de X, mas de Y." / "Mais do que X, é Y."
- "Y, e não X." / "Y em vez de X." (variante recente, muito comum)
- Correção: afirmar Y diretamente. "A chave é o teste, não a ferramenta." vira "O teste define o resultado."
- Exceção: a negação de posicionamento que o guia de marca autoriza (ex.: "não é para quem…") não é vício.

**2.4 Regra de três forçada.** Trios de adjetivos, substantivos ou cláusulas que dão ar de completude.
- Ex.: "Um processo eficiente, escalável e seguro, pensado para crescer com o seu negócio."
- Correção: manter só os itens que têm função; dois ou um, se forem os que importam.

**2.5 Sinônimo pomposo.** Palavra rebuscada no lugar da simples. Texto humano tende a usar a palavra
comum; texto gerado escolhe a versão solene.
- utilizar (usar), realizar (fazer), adquirir (comprar), possibilitar (permitir), viabilizar (tornar
  possível), concretizar (fazer acontecer), otimizar (melhorar), efetuar (fazer), adentrar (entrar).
- Correção: a palavra comum. "Usar", "fazer", "comprar", "permitir".

**2.6 Ciclo de sinônimos.** Trocar o nome de uma coisa só para variar: "a ferramenta… o sistema… a
plataforma… a solução" para o mesmo produto. Texto humano bem escrito também evita repetição, mas o
ciclo de nomes para uma mesma coisa confunde quem lê.
- Correção: um nome por coisa, repetido quando necessário.

**2.7 Lista tratada como entidade.** Abertura que define um termo genérico ou uma lista como se fosse
um objeto do mundo real: "O guia de marketing é uma coleção de…" ou "A lista de ferramentas é um
conjunto de softwares…". Confunde o título com o assunto.
- Correção: abrir pelo assunto que o leitor precisa entender.

---

## 3. Formatação e estrutura

Formatação sozinha não prova nada. Padrões que se acumulam, sim.

**3.1 Caixa-alta em cada palavra (Title Case) em subtítulos.** "Benefícios Da Automação Na Operação".
O acervo usa caixa-alta só na primeira palavra e em nomes próprios. Sinal fraco isolado; forte quando
todos os subtítulos do texto seguem a mesma regra.

**3.2 Negrito espalhado.** Negrito no meio de frase, em termos que não são definição, ou em quase todo
parágrafo. Negrito em rótulos de lista é o caso comum.
- Correção: negrito só para o termo que está sendo definido, quando o formato pede.

**3.3 Lista "rótulo: texto" em série.** Vários itens no mesmo molde: "**Velocidade:** …", "**Custo:** …",
"**Escala:** …". Lista vertical onde dois parágrafos de prosa leriam melhor.
- Correção: prosa, ou lista só quando os itens são paralelos e curtos.

**3.4 Hierarquia de títulos errada.** Mais de um H1 no texto, H1 no corpo (o acervo proíbe), ou pular
de H2 para H4. O título vem do campo próprio do CMS.

**3.5 Emoji em título ou item de lista.** Sinal forte em texto de marca. O acervo não usa emoji em copy
de produção.

**3.6 Aspas curvas e apóstrofo curvo.** Sinal fraco. O editor do WordPress converte aspas sozinho, então
não basta para acusar ninguém. Só entra no conjunto se o texto veio de fora do editor.

**3.7 Travessão como muleta.** O travessão (—) usado no lugar de vírgula, parênteses ou dois-pontos, e
em sequência. Sinal forte quando aparece em grupo. Um travessão isolado não é sinal. Modelos mais novos
evitam o travessão quase por completo, então a ausência também não prova nada.

**3.8 Markdown dentro de HTML.** `**negrito**`, `## Título`, `- item` ou `[link](url)` em texto que deveria
ser HTML do editor. Sinal técnico forte: o texto veio de um chat, não do fluxo do acervo.

**3.9 Fecho-resumo.** Parágrafo final que repete o texto: "Em suma", "Em conclusão", "Resumindo", ou a
seção "Conclusão" com os pontos já ditos. Texto de enciclopédia gerado por IA é especialmente marcado
por isso.
- Correção: terminar no último fato, dado ou próxima ação concreta. Sem parágrafo de recapitulação.

---

## 4. Vazamentos de conversa e marcas de ferramenta

Esta seção é a mais grave: um texto com isso não pode ir ao ar.

**4.1 Frases de chat coladas no texto.** "Claro! Aqui está o artigo revisado:", "Espero que isso ajude.",
"Se precisar de mais alguma coisa, é só avisar.", "Segue a versão ajustada:".
- Correção: cortar. Bloqueia a publicação.

**4.2 Limite de conhecimento.** "Até a minha última atualização…", "Em meu conhecimento até [data]…",
"Não tenho informações posteriores a…". Texto publicado não diz isso.
- Correção: cortar e, se a informação for necessária, buscar a fonte atual e datar o fato.

**4.3 Aviso de disponibilidade de fonte.** "Embora as informações específicas sejam limitadas…", "Com base
nas informações disponíveis…", "Não há dados amplamente documentados sobre…", "Esta análise se baseia
nas fontes disponíveis…", "Recomenda-se consultar fontes oficiais…". A IA tenta cobrir lacuna com ressalva
em vez de dizer o que não sabe.
- Correção: dizer o que é conhecido e marcar a lacuna como `[NECESSITA FONTE]`, ou cortar a seção.

**4.4 Correção de postura.** "Deve ser tratado como X, e não como Y." "O guia não estabelece que… ele
orienta…" "Não deve ser confundido com…". Versão recente do paralelismo negativo (seção 2.3): contrapõe
uma leitura que ninguém sustentou.
- Correção: afirmar o que é, com fonte. Se houver leitura errada que vale corrigir, citar quem a sustenta.

**4.5 Placeholder.** "[Nome]", "[inserir link]", "[Título do artigo 1]", "(adicione sua URL aqui)",
"[Data]", "{{variável}}", "Lorem ipsum". Texto-modelo que não foi preenchido.
- Correção: preencher com dado real. Se não há dado, o texto não está pronto: bloquear a publicação.

**4.6 Corte abrupto.** Texto que termina no meio da frase, da lista ou da tabela. Pode ser limite de
resposta da ferramenta, cópia mal feita ou texto incompleto.
- Correção: conferir o fim do arquivo antes de publicar.

**4.7 Rastros de ferramenta.** Adição nossa, não do Wikipedia:
- `utm_source=chatgpt.com` (ou similar) em links de fontes;
- marcadores de citação colados no texto (ex.: sequências com `†` ou `source`);
- links para páginas de compartilhamento de chat, em vez da fonte.
- Correção: trocar pela URL da fonte primária, sem parâmetro de origem. Bloqueia a publicação.

---

## 5. Sinais fracos e falsos positivos

Estes sozinhos não justificam acusação nem reescrita. Entram no conjunto, nunca como prova.

- **Gramática perfeita.** Muitos redatores profissionais escrevem sem erro.
- **Registro misto.** Informal e técnico no mesmo texto é comum em quem é da área técnica, jovem ou com
  estilo próprio.
- **Texto "robótico" ou "burocrático".** Impressão de leitor não é critério. Use os sinais concretos.
- **Formal ou acadêmico.** Só as palavras específicas da seção 2.1 contam, não o tom formal em si.
- **Transições isoladas.** "Além disso", "Adicionalmente", "Consequentemente", "Notavelmente" no começo de
  frase aparecem muito em texto gerado de versões antigas, mas são usadas por humanos. Só conta se o texto
  inteiro for assim.
- **Sem fonte.** Muito texto humano também não cita. Afirmação sem fonte é sinal para o fato, não para a
  autoria.
- **Markup correto.** Hoje quase todo editor entrega HTML válido.

---

## 6. O que tende a aparecer em texto humano

Para não confundir estilo próprio com padrão gerado. Em análises de texto enciclopédico, estes aparecem
com mais frequência em texto humano, por isso a ausência deles em um texto não é prova, e a presença é
sinal de que o texto não é gerado em massa:

- Frases simples com "é" e "tem" ("há um", "ele tem").
- Verbos simples: "escreveu" (não "redigiu"), "usou" (não "utilizou"), "tentou" (não "buscou").
- Superlativos e afirmações definitivas quando são verdadeiras: "é o único", "foi o primeiro".
- Intensificadores e qualificadores em lugares naturais: "bem", "muito", "quase", "praticamente".
- Construções de fala escrita: "para", "pra", "a gente" (quando a marca permite), frases longas ou
  parentes-de-um-desabafo.

Regra: a presença desses itens não prova autoria humana, e nenhum deles deve ser fabricado para disfarçar
um texto. Se a intenção é texto simples, escreva simples.

---

## 7. Como usar

**Ao escrever (redação):**
1. Escreva com fato específico, fonte e caso. Antes de qualquer revisão, confira a seção 1.
2. Depois do rascunho, passe pelas seções 2 e 3 só nos trechos que soam genéricos.
3. Confira a seção 4 antes de publicar: é a única que bloqueia.

**Ao revisar (agente `revisor-editorial`, passo 3b):**
1. Marque o sinal citando seção, trecho e padrão. Ex.: "§1.8 atribuição vaga — 'estudos mostram que…' sem
   nome. Correção: nomear a fonte ou marcar `[NECESSITA FONTE]`."
2. Agrupe por gravidade: seção 4 primeiro (bloqueia), depois 1 (conteúdo), 2 e 3 (estilo).
3. Não reescreva o texto inteiro. Se um trecho inteiro cai no padrão, aponte e proponha a correção.
4. Não afirme autoria. A lista mostra padrões; a decisão de publicar é humana.

**Caso típico no acervo:** um artigo com seções 1.8, 1.9 e 3.9 — atribuição vaga, conclusão-esquema e
fecho-resumo. A revisão não troca palavra: pede as fontes dos estudos, corta o bloco de desafios sem
dado e encerra no último fato da seção.

---

## 8. Nota de prontidão antes de entregar

Complementa a lista: depois de corrigir os sinais, dê de 1 a 10 em cada dimensão. Abaixo de 35/50, o
texto volta para revisão antes de ir ao revisor ou ao humano. A nota é de quem escreveu, não um veredito
de autoria.

| Dimensão | Pergunta | Sinais do catálogo que derrubam a nota |
| --- | --- | --- |
| Direto | o texto afirma ou anuncia? | 1.1, 1.6, 2.3, 4.3 |
| Ritmo | as frases variam ou batem no mesmo compasso? | 2.4, 3.3, 3.7 |
| Confiança | respeita a inteligência de quem lê? | 1.9, 3.9, metadiscurso |
| Autenticidade | soa como gente do setor contando o que viu? | 2.1, 2.5, 4.1 |
| Densidade | tem frase que dá para cortar sem perder nada? | 1.2, 1.4, 1.5, frase portátil |

Ideia de nota por dimensão adaptada do projeto open source `stop-slop` (licença MIT).
As regras absolutas dele (cortar todo advérbio, proibir toda voz passiva) não valem aqui: a voz da marca
usa "extremamente" e "depende" de propósito.
