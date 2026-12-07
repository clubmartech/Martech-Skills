# Notícia

Ancorada num fato datado e numa fonte externa específica — o oposto do artigo evergreen, que não depende de nenhum evento recente para continuar fazendo sentido. Se o texto vai ficar desatualizado ou sem sentido em seis meses porque descreve um anúncio, uma mudança de produto ou uma decisão regulatória específica, é notícia, não artigo.

**Nota de maturidade deste formato**: diferente de artigo e verbete, não existe um documento de linha editorial formal e anterior para notícia — o padrão abaixo foi reconstruído a partir da prática e da leitura de exemplos reais publicados no site. Trate como o padrão vigente, mas espere que ele evolua mais que os outros dois formatos.

**Exemplos de referência**: notícias já publicadas no seu site — leia 2-3 antes de escrever, porque o formato varia um pouco entre "Narrativa evolutiva" (a maioria) e "Notícia de produto" (mais raro).

## Tamanho

**600–800 palavras de texto puro**. Bem mais curto que artigo e na mesma faixa do verbete: notícia informa rápido sobre um fato, com espaço para o que muda na operação do leitor. Abaixo de 600, falta contexto ou a lista acionável; acima de 800, o texto virou artigo.

## Mídia interna

Até **um visual** ligado ao fato central (infográfico, gráfico, mapa, print oficial) e até **um embed** da fonte oficial (vídeo, podcast ou post). Entra logo após a primeira lista. Notícia de evolução (abaixo) ganha mais até **dois visuais dentro do bloco "O que mudou"**. Escolha do formato, prints, embeds e teto: [`midia-interna.md`](midia-interna.md).

## Bloco obrigatório em notícia de evolução

Quando o fato é uma **nova versão ou evolução** de software, modelo de IA, plataforma, API, recurso ou produto (5.1 → 5.2, v2, "novo modelo", "atualização do recurso X"), a notícia traz o H2 **"O que mudou em relação a [versão anterior]"**, logo depois de "O que foi anunciado":

- **Lista curta do que melhorou ou mudou**, sempre com o número da fonte e a comparação explícita com a versão anterior: velocidade, preço, limites, contexto, benchmarks, recursos que entraram ou saíram, o que piorou. Mude itens da lista do anúncio para cá em vez de repeti-los, para caber nas 800 palavras.
- **Gráfico comparativo da evolução** (versão anterior × nova, barras agrupadas por métrica, escala a partir de zero), feito só com os números publicados pela fonte. Benchmark é declaração do fornecedor: a legenda diz isso.
- **Print oficial do benchmark** quando a empresa publica tabela ou gráfico na página do anúncio: captura própria da página pública, recorte fiel, crédito "Reprodução: NOME, DD/MM/AAAA" (regras de print em [`midia-interna.md`](midia-interna.md) §4).
- Se a fonte não comparar com a versão anterior, o bloco diz isso numa frase e mostra só o que mudou de recurso, sem inventar a comparação.
- No `meta.json`, `"evolucao": {"anterior": "nome da versão anterior", "nova": "nome da nova"}`; o validador exige o H2 e libera os dois visuais extras.

## O esqueleto — formato "Narrativa evolutiva" (o mais comum)

1. **Parágrafo de abertura sem H2** — gancho contextual sobre o fato, não um lide jornalístico clássico de "quem, o quê, quando, onde". Situa o leitor no que aconteceu antes de nomear a fonte.
2. **H2 "O que foi anunciado" / "O que muda exatamente"** — bullets com o fato central, sempre citando a fonte por nome dentro do texto: "Segundo [nome da fonte, linkado]:". Em nova versão de software ou modelo, segue-se o bloco "O que mudou em relação a…" (seção acima).
3. **H2 explicando por que isso importa para quem faz marketing/martech** — a ponte entre o fato de mercado/tecnologia e a aplicação prática. Esta seção faz, num parágrafo, o trabalho que um artigo de blog faria no corpo inteiro.
4. **H2 com lista acionável** ("O que observar na sua operação", "O que fazer antes da data") — bullets com o início de cada item em `<strong>`.
5. **H2 opcional de contextualização** — quando o fato usa um termo ou conceito que o leitor pode não conhecer ("O que 'modelo aberto' significa na prática"), explicado rapidamente antes de voltar ao fato.
6. **H2 final fixo: "E agora?"** (ou variante "O que isso significa") — fechamento com leitura de consequência e tom de acompanhamento, não uma conclusão fechada — a notícia está aberta porque o fato ainda está se desdobrando.
7. **Sem bloco de referências no corpo.** Nunca escreva no corpo o fecho "Consulte as referências na íntegra nos links", o antigo "Consulte o artigo na íntegra no link:" nem uma lista de fontes no fim. O tema monta esse bloco sozinho a partir do meta field `link-sources` (abaixo); escrito no corpo, ele aparece duplicado. O texto termina em "E agora?". Fonte citada no meio do texto ("Segundo [fonte, linkada]:") continua valendo.
8. **2-3 links internos** para posts do blog ou verbetes relacionados, inseridos no meio do texto.

## Convenções específicas de notícia

- **Sempre citar a fonte por nome, linkada, logo no início** — nunca atribuir um fato a "especialistas dizem" ou fonte não identificada. Confirme a URL da fonte responde antes de citar (não invente URL); se a fonte bloqueia acesso automatizado mas existe, confirme via um caminho alternativo (RSS, cache) antes de linkar.
- **Ao atualizar uma notícia antiga já indexada**: nunca reescreva o fato e a data original. Adicione um bloco novo tipo "Atualização de [mês/ano]" explicando o que mudou, preservando o texto original — o texto antigo pode já estar citado ou indexado em algum lugar, e reescrevê-lo quebra essa referência.
- **Nota de atualização em notícia recente**: parágrafo no topo, começando com `<strong>Atualização (DD/MM/AAAA):</strong>`, a mais nova primeiro. **Uma nota por dia por post.** Se surgir fato novo no mesmo dia, funda com a nota existente num parágrafo só, ligando os fatos ("contudo", "ainda segundo"), em vez de criar "Atualização (DD/MM, tarde)". **Seja sucinto:** 60 a 95 palavras, só o fato novo, a fonte linkada e o que ainda falta confirmar. Detalhe de bastidor, lista de nomes e contexto que já está no corpo ficam de fora.
- **Zero travessão como muleta de pontuação** e aspas sempre como entidade HTML correta (`&#8220;` / `&#8221;`), não aspas retas coladas no texto.

## Temas delicados e personalidades

Polêmica não é motivo para omitir o fato. Escândalo, acusação, investigação, vida pessoal que virou assunto público, renúncia sob pressão: a notícia conta o que aconteceu, com a mesma régua de fonte das outras pautas. O cuidado está em **como** cada afirmação entra, não em deixá-la de fora.

- **Fato público e confirmado entra como fato.** Admissão da própria pessoa (carta, e-mail publicado pela empresa, entrevista), comunicado oficial, documento regulatório ou decisão judicial: diga o que foi dito, atribuído à fonte. Ex.: "Em e-mail publicado pela empresa, o executivo admitiu ter descumprido a política interna."
- **O que só a imprensa afirma entra atribuído ou com "supostamente".** "Segundo reportagens do [veículo, linkado]…", "a pessoa, que seria ligada a um concorrente…", "supostamente". Sempre o veículo nomeado e linkado no `link-sources`; nunca "rumores apontam".
- **Causa só com fonte.** Se a empresa não declarou o motivo, o texto diz isso e pode apresentar o encadeamento público dos fatos ("a renúncia veio quatro dias depois de…", "reportagens associam a saída a…"). Não transforme sequência em causa com voz própria.
- **Limites que continuam valendo:** nada de detalhe íntimo além do que a própria pessoa ou a fonte tornou público; terceiros sem papel público (família, a outra pessoa envolvida) sem nome e sem foto, salvo se o nome já for o centro do fato em fonte oficial; nenhum juízo moral ou adjetivo ("escandaloso", "vergonhoso"); acusação não comprovada nunca vira afirmação.
- **Confirmar antes, não travar.** Pauta assim segue o fluxo normal, mas o ângulo é confirmado com quem responde pela linha editorial antes de publicar. Na confirmação, mostre quais fatos entram como confirmados e quais entram atribuídos à imprensa.
- **Foto de personalidade pode ilustrar a matéria** (quem saiu, quem assumiu), pelas regras de `midia-interna.md` §4.1: foto real de fonte oficial, com crédito, nunca imagem gerada da pessoa.

## Frontmatter específico de notícia

Notícia tem campos de frontmatter que não existem em artigo nem verbete, usados para organizar a fila de produção antes da publicação:

```yaml
titulo: 'Título factual, geralmente citando o nome da empresa/produto/lei envolvida'
tipo: noticia
site: seu-site
slug: slug-do-fato
status: draft
tema: 'Categoria temática — ex: "SEO técnico e orgânico", "IA aplicada ao marketing"'
formato: 'Narrativa evolutiva'   # ou "Notícia de produto"
modulo_curso: 'M6'   # módulo do curso ao qual o tema se relaciona, se aplicável
palavra_chave_principal: 'expressão foco de SEO'
angulo_geografico: 'Brasil / EUA (efeito global) / etc — de onde vem o fato e onde ele repercute'
meta_description: 'Resumo de 1-3 frases'
fontes: ['https://url-da-fonte-principal', 'https://outra-fonte-se-houver']
criado: 'YYYY-MM-DD'
autor: Nome da Pessoa Autora
autor_cargo: Cargo da pessoa autora
autor_url: https://seusite.com.br/autor/slug-da-pessoa/
autor_linkedin: https://www.linkedin.com/in/perfil-da-pessoa/
```

## Meta fields do WordPress (CPT de notícias)

No nosso site, notícia é um CPT próprio (`noticias`). O que sobrevive à publicação, além do conteúdo, são a taxonomia e os meta fields customizados — não confie só no frontmatter local: grave estes campos explicitamente ao criar o post (por MCP, REST ou wp-cli). Se o plugin de SEO recusar meta pela mesma via, grave os metadados de SEO pela via própria dele.

- **Categoria:** um **termo da taxonomia `category`** (a mesma dos artigos e do glossário), não um meta solto. **Uma categoria principal por notícia**, escolhida entre os termos existentes (no nosso site: `midia-paga` · `seo-geo` · `ia-aplicada-ao-marketing` · `agentes-de-ia` · `inteligencia-artificial` · `seguranca` · `dados` · `redes-sociais` · `e-commerce` · `crm` · `compliance` · `tecnologia` · `design` · `marketing` · `mercado-e-negocios`). Termo novo só com decisão de quem responde pela taxonomia. O campo `tema` do frontmatter local continua valendo como rótulo editorial.
- **Tags:** de 6 a 10 tags em `post_tag`, **diferentes das categorias**: empresa, produto, recurso, modelo de IA, sigla e conceito citados. Minúsculas, exceto marca, sigla e nome próprio; sem ano, sem tag genérica ("marketing", "tecnologia", "notícia"); reaproveite a grafia de tags já existentes.
- `link-sources`: array de objetos `{title_news, source_news}`, um por fonte citada — corresponde ao campo `fontes` do frontmatter local, também precisa ser montado e gravado manualmente ao publicar. **É o único lugar das referências**: o link oficial do produto ou serviço vai primeiro, depois a fonte primária e as demais; todos com resposta 200. Nunca repita a lista no corpo (ver item 7 do esqueleto). Ao conferir uma notícia publicada, leia o corpo e confirme que não sobrou bloco de referências.

**Antes de subir:** rode o validador da skill (`scripts/validar_conteudo.py`, uso no SKILL.md, seção "Antes de publicar"). Notícia reprovada não sobe; item CONFERIR é resolvido com a fonte aberta.

Um CPT de notícias pode não ter suporte nativo a `author` nem `custom-fields` — confirme o post type correto antes de publicar: é diferente do post comum de blog.
