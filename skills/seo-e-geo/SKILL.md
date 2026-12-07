---
name: seo-e-geo
description: >-
  Visibilidade em busca nas cinco camadas — SEO (ranking), AEO (resposta direta, snippet, PAA,
  voz), GEO (citado por ChatGPT, Perplexity, Gemini, AI Overviews), AIO (marca como entidade) e
  SXO (pós-clique que converte): diz qual camada está quebrada e qual suíte ou skill resolve cada
  item. Use para "SEO", "AEO", "GEO", "AIO", "SXO", "keyword", "meta description", "linkagem
  interna", "featured snippet", "schema", "llms.txt", "robots.txt", "Search Console",
  "canibalização", "nota Rank Math", "aparecer no ChatGPT", "citabilidade", "entidade", "auditoria SEO",
  "sitemap", "redirect". NÃO use para escrever o conteúdo (`redacao-editorial`) nem gravar meta ou
  schema no CMS (`site-wordpress`).
---

# Visibilidade em busca — as cinco camadas

Ranquear deixou de ser o trabalho inteiro. Uma página pode estar em primeiro lugar e não ser lida (a resposta foi dada no snippet), ser lida e não ser citada pela IA, ser citada e a marca não ser reconhecida como fonte, e ser tudo isso e não converter. São cinco problemas distintos, com cinco diagnósticos e cinco correções — tratá-los como "SEO" é o que faz o trabalho render pouco.

## As cinco camadas

| Camada | O que otimiza | Quem consome | Sinal de que está quebrada |
| --- | --- | --- | --- |
| **SEO** — buscador | posição na lista de resultados | crawler e algoritmo de ranking | impressão baixa; a página não aparece para o termo |
| **AEO** — resposta direta | ser **a** resposta extraída (snippet, "também perguntam", voz) | o buscador, que responde sem o clique | impressão alta, CTR baixo; a resposta está lá e não é sua |
| **GEO** — geradores | ser citado dentro da resposta de uma IA | ChatGPT, Perplexity, Gemini, AI Overviews, Copilot | o tema é seu e a IA cita concorrente |
| **AIO** — modelo | a marca existir como **entidade** que o modelo reconhece | o modelo, no treino e na recuperação | a IA não sabe quem você é, erra o que você faz, ou confunde com outra marca |
| **SXO** — pós-clique | o visitante que chegou resolver o que veio fazer | a pessoa | tráfego que cresce sem conversão que cresça junto |

**A ordem importa.** Sem SEO não há impressão para AEO capturar. Sem conteúdo citável não há GEO. Sem entidade reconhecida o GEO rende menos. E sem SXO tudo isso vira tráfego que não paga. Diagnostique de cima para baixo, corrija onde a evidência apontar — nunca as cinco ao mesmo tempo.

## O que cada camada exige, e onde se resolve

| Camada | Itens de trabalho | Onde resolver |
| --- | --- | --- |
| **SEO** | clusters de alta intenção · on-page e técnico · backlinks e autoridade · velocidade e rastreabilidade · atualização periódica do que já existe | suíte de SEO (`/seo …`): cluster, page, technical, backlinks, sitemap, drift |
| **AEO** | resposta objetiva no primeiro bloco · schema de FAQ e passo a passo · cobertura das perguntas relacionadas · alvo de snippet em destaque · consultas de voz e mobile | método em [`references/aeo-resposta-direta.md`](references/aeo-resposta-direta.md) + `/seo schema` para o markup |
| **GEO** | citação nos geradores · conteúdo factual e rico em entidades · sinais de E-E-A-T · menções fora do próprio site · tabela, título e FAQ que a máquina consegue recortar | suíte de GEO (`/geo …`): citability, platforms, crawlers, llmstxt, brands |
| **AIO** | presença nas fontes que alimentam modelo · rastro em Wikipedia, Wikidata e repositórios públicos · mensagem consistente em toda a web · fato verificável em fonte de terceiro · permanência ao longo do tempo | método em [`references/aio-presenca-em-modelo.md`](references/aio-presenca-em-modelo.md) + `/geo brands` para medir |
| **SXO** | página rápida no celular · conteúdo casado com a intenção real · chamada clara · teste contínuo de conversão · jornada sem atrito depois do clique | método em [`references/sxo-pos-clique.md`](references/sxo-pos-clique.md) + `/seo sxo` para a leitura reversa da SERP |

Matriz item a item, com o comando exato e o que nenhuma ferramenta faz: [`references/camadas-de-visibilidade.md`](references/camadas-de-visibilidade.md).

## Dado antes de opinião

Prioridade sai do console de busca e do diagnóstico já feito, não da intuição. Leia o que existe antes de propor — não refaça análise que já está lá. Se o dado não existe, a recomendação é hipótese e se declara assim.

Cada camada tem a sua métrica, e confundi-las produz conclusão errada:

| Camada | Métrica que prova | O que **não** prova nada |
| --- | --- | --- |
| SEO | impressão e posição média por consulta | volume de palavras publicado |
| AEO | CTR por consulta; presença no bloco de resposta | ter marcado FAQ no HTML |
| GEO | citações medidas em consultas reais aos geradores | score de citabilidade sozinho |
| AIO | menções e consistência da entidade fora do site | quantidade de posts sobre a marca |
| SXO | conversão por página de entrada | tempo na página |

## Regras de trabalho

1. **Uma keyword-foco por URL.** Antes de criar, confira o slug e busque sinônimos no acervo. Canibalização se resolve consolidando (redirect + fusão), não publicando outra página.
2. **Title e meta description são copy**, não lista de termos: caixa normal, limite de caracteres, promessa concreta da página.
3. **A pergunta é respondida no primeiro bloco**, de forma objetiva e com fonte verificável — é o que serve AEO e GEO ao mesmo tempo.
4. **Link interno com deep link e âncora descritiva**; referência externa aponta para a matéria original.
5. **Afirmação citável:** uma ideia, um dado, uma fonte por frase. Entidades nomeadas por extenso ao menos uma vez. Tabela e subtítulo no lugar de parágrafo corrido quando o conteúdo é comparativo ou sequencial.
6. **Entidade antes de volume (AIO):** a marca precisa dizer a mesma coisa em todo lugar onde aparece. Repetir mensagem inconsistente ensina o modelo errado.
7. **Arquivos de diretriz (`llms.txt`, `robots.txt`) têm fonte versionada**: edite a fonte e republique; a saída da suíte é diff de sugestões, nunca substituto. Não bloqueie crawler de IA sem decisão explícita.
8. **Toda página de entrada tem uma ação pretendida.** Se não dá para dizer qual é, o problema não é de SEO.
9. **Nota do Rank Math acima de 80** em todo conteúdo com keyword, sem fórmula de clique nem texto de enchimento: pauta nova já nasce assim; o publicado melhora por uma premissa por conteúdo, parando no passo que chega a 81.
10. **Mudança em produção** (meta, redirect, robots, `llms.txt`, schema injetado): pergunte antes.

## Entregável padrão

Tabela: URL · camada afetada · problema observado · evidência · ação · impacto esperado · esforço · reversível?. Termine com o que **não** foi verificado. Nunca declare "otimizado" sem reler a página publicada.

Auditoria completa roda as suítes de SEO e de GEO e entrega **um** relatório consolidado no idioma do projeto — não dois relatórios soltos.

## Referências

| Se a pergunta é… | Abra |
| --- | --- |
| qual camada resolve cada item, comando exato, o que nenhuma ferramenta cobre | [`references/camadas-de-visibilidade.md`](references/camadas-de-visibilidade.md) |
| como escrever a resposta que é extraída, schema de FAQ e passo a passo, perguntas relacionadas, voz | [`references/aeo-resposta-direta.md`](references/aeo-resposta-direta.md) |
| como a marca vira entidade reconhecida por modelo, e o que nunca fazer para isso | [`references/aio-presenca-em-modelo.md`](references/aio-presenca-em-modelo.md) |
| por que a página ranqueia e não converte; intenção, chamada, jornada pós-clique | [`references/sxo-pos-clique.md`](references/sxo-pos-clique.md) |
| nota do Rank Math: critérios e pesos, keyword certa, pauta que nasce acima de 80, rodada de melhoria com premissa por conteúdo | [`references/nota-rank-math.md`](references/nota-rank-math.md) |
| core update anunciado, em curso ou recém-concluído; quando analisar, o que comparar, o que não mexer | [`references/core-update.md`](references/core-update.md) |
| tema visual do relatório e configuração white-label | [`assets/`](assets) |

## Medição reproduzível de presença em IA

Separar menção de marca, citação com fonte, domínio consultado, visita encaminhada e conversão. Defina conjunto de consultas, intenção, idioma/localidade, plataforma/modelo quando identificável, data, contexto da sessão e repetições; registre resultado e fonte citada por resposta. Contagens e taxas usam denominador explícito. Um painel de fornecedor ou amostra de projetos descreve seu corpus, sem representar toda a web; citação não comprova visita ou venda. Rever acesso técnico, conteúdo próprio, menções externas e jornada pós-clique conforme a evidência, sem prometer presença garantida.

## Diagnóstico por URL e revisão em 90 dias

Quando houver plano de evolução, registre no dia 0 uma linha por URL prioritária: URL canônica, objetivo e CTA, HTML disponível ao crawler, evidência de indexação, consultas e citações observadas (amostra/método acima), conversão e denominadores, janela, responsável e intervenção proposta. Use HTML/renderização, Search Console, amostra de motores de IA e analytics respectivamente; marque cada medida sem acesso como desconhecida, nunca zero. Priorize primeiro o bloqueio comprovado e tenha comparação ou hipótese quando não houver causalidade clara.

Cheque em 30 dias a implementação e o reteste técnico, em 60 os sinais intermediários, e em 90 compare janelas equivalentes e decida manter, iterar ou reverter. Anote sazonalidade, atualização de mecanismo, mudança de tracking e atraso de recrawl; menção, indexação, clique e conversão não se substituem. Se houver pouco volume, declare inconclusivo e não force decisão causal. O plano não autoriza publicação nem agendamento.


## Guard-rails

Rascunho, análise e proposta: livre. Meta, redirect, robots, `llms.txt` no servidor, schema injetado, bloqueio de crawler, edição em site de terceiro (enciclopédia, base de dados pública, diretório): pergunte antes.
