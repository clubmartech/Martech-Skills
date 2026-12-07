# As cinco camadas, item a item

Referência da skill de visibilidade em busca. Abra quando a pergunta for "quem resolve isso" — qual suíte, qual comando, qual skill, ou se é método que nenhuma ferramenta cobre.

Nomes de comando variam por instalação. Confira o que está disponível antes de prometer uma saída; o roteamento abaixo vale mesmo quando o nome do comando muda.

## SEO — aparecer na lista

| Item | Onde se resolve | O que nenhuma ferramenta faz por você |
| --- | --- | --- |
| Clusters de alta intenção | `/seo cluster` (agrupa por sobreposição de resultados, não por semelhança de palavra) | decidir quais clusters o negócio consegue defender |
| On-page e técnico | `/seo page`, `/seo technical` | priorizar: a suíte lista tudo, você escolhe o que vira tarefa |
| Backlinks e autoridade | `/seo backlinks` | conseguir o link — isso é relação, não auditoria |
| Velocidade e rastreabilidade | `/seo technical` + medição de campo | separar problema de servidor de problema de página |
| Atualização periódica | `/seo drift` compara com uma linha de base gravada | ter a linha de base. Sem baseline anterior não há delta |

**Regra de esforço:** atualizar e consolidar o que já ranqueia costuma render mais que publicar página nova — principalmente quando há canibalização. Verifique isso antes de aceitar um pedido de "mais conteúdo".

**Robots.txt não barra tudo que é Google (2026-11-23).** O Google documentou 12 clientes que já existiam: seis crawlers de caso especial que **ignoram o robots.txt** (entre eles o `pageburst`, que renderiza páginas de destino para a qualidade de anúncios) e seis fetchers acionados pelo usuário (como `Chrome-Lighthouse`, do PageSpeed Insights, e `GoogleDocs`, de `IMPORTHTML` no Sheets), que em geral também o ignoram ([changelog](https://developers.google.com/crawling/docs/changelog) · [visão geral dos crawlers](https://developers.google.com/search/docs/crawling-indexing/overview-google-crawlers) · [notícia do Club Martech](https://clubmartech.com.br/noticias/google-documenta-crawlers-fetchers/)). Na auditoria técnica: (a) filtre esses user agents nos logs antes de ler tráfego; (b) controle de acesso para eles é firewall/CDN, não robots.txt, e user agent se copia — valide a origem antes de liberar ou bloquear; (c) regra ampla por user agent pode derrubar PageSpeed e busca de imagem de e-mail; (d) LP de anúncio responde sem login nem desafio a requisição de renderização. Reconfira o catálogo quando o changelog ganhar entrada.

**Botão de voltar é política de spam.** Back button hijacking (manipular o histórico para impedir a volta imediata) sofre ação manual ou rebaixamento desde 15/06/2026; o FAQ de 23/11/2026 esclarece que importar código de plataforma de anúncio é permitido, mas **a página responde pelo comportamento**, vale também para visita vinda de rede social, e-mail ou mídia paga aberta no navegador e para o Discover; abrir no app fica fora ([políticas de spam](https://developers.google.com/search/docs/essentials/spam-policies) · [notícia do Club Martech](https://clubmartech.com.br/noticias/google-back-button-hijacking-faq/)). Na auditoria de página de entrada: abrir a partir de anúncio, e-mail e rede social em navegador comum e apertar voltar (tem de voltar em um clique); listar scripts de terceiros (pop-up de saída, recomendação, anúncio) que inserem ou trocam entradas no histórico; conferir ações manuais no Search Console.

## AEO — ser a resposta

| Item | Onde se resolve |
| --- | --- |
| Resposta objetiva no primeiro bloco | método próprio: [`aeo-resposta-direta.md`](aeo-resposta-direta.md) |
| Schema de FAQ e de passo a passo | `/seo schema` gera e valida; leia a ressalva sobre resultado rico na referência de AEO |
| Cobertura de perguntas relacionadas | leitura da própria SERP + console de busca (as consultas com impressão e sem clique) |
| Alvo de snippet em destaque | método próprio; nenhuma suíte garante posição zero |
| Consultas de voz e mobile | método próprio + verificação de leitura em tela pequena |

## GEO — ser citado pelo gerador

| Item | Onde se resolve |
| --- | --- |
| Citação em ChatGPT, Perplexity, Gemini, AI Overviews | `/geo citability`, `/geo platforms` |
| Conteúdo factual e rico em entidades | `/geo content` mede; a reescrita é editorial |
| Sinais de E-E-A-T | `/geo content`, `/seo content` |
| Menções fora do próprio site | `/geo brands` |
| Estrutura recortável (tabela, título, FAQ) | `/geo citability` aponta; a correção é de redação |

Acesso do crawler de IA e arquivo de diretriz: `/geo crawlers`, `/geo llmstxt`. **`llms.txt` é padrão emergente e não é lido pelo buscador** — serve a quem escolher segui-lo. Não troque trabalho de conteúdo por trabalho de arquivo.

**Score não é citação.** Citabilidade alta é hipótese. A prova é perguntar ao gerador o que o público perguntaria e registrar quem foi citado, com data — o resultado muda sem aviso e não é reproduzível.

**Expectativa de clique em superfície de IA.** Experimento randomizado com 1.100 usuários nos EUA, em preprint sem revisão por pares (arXiv 2608.18352, 18/08/2026), mediu queda de 18,8 p.p. na taxa de cliques para sites quando **todas** as buscas iam para o AI Mode (IC 95%: −22,2 a −15,3), em sete dias ([preprint](https://arxiv.org/abs/2608.18352) · [notícia do Club Martech](https://clubmartech.com.br/noticias/ai-mode-cliques-estudo/)). Use como cenário de planejamento, não como projeção do site: plano que depende de clique orgânico precisa de um cenário com menos cliques, e a medição de GEO separa impressão e clique nas buscas com AI Overviews/AI Mode (relatório de IA generativa do Search Console) por página e tipo de consulta antes de atribuir queda à IA.

## AIO — existir como entidade

| Item | Onde se resolve |
| --- | --- |
| Presença nas fontes que alimentam modelo | `/geo brands` mede o que já existe |
| Rastro em enciclopédia, base de dados aberta e repositório público | método próprio: [`aio-presenca-em-modelo.md`](aio-presenca-em-modelo.md) — com limite ético explícito |
| Mensagem consistente em toda a web | método próprio (inventário de perfis e correção de divergência) |
| Fato verificável em fonte de terceiro | assessoria, dado próprio publicado, participação em veículo — não é tarefa de SEO |
| Permanência ao longo do tempo | recorrência: o que aparece uma vez e some não vira entidade |

## SXO — resolver depois do clique

| Item | Onde se resolve |
| --- | --- |
| Página rápida no celular | medição de campo + skill `infra-web` |
| Conteúdo casado com a intenção | `/seo sxo` lê a SERP ao contrário e acusa tipo de página errado |
| Chamada clara | método próprio: [`sxo-pos-clique.md`](sxo-pos-clique.md) |
| Teste contínuo de conversão | skill `dados-e-metricas` para desenho e leitura do teste |
| Jornada sem atrito | método próprio; o gargalo costuma estar fora da página |

## Quando mais de uma dispara

| Pedido | Vai para |
| --- | --- |
| "auditoria de SEO" sem mais contexto | comece pela camada com evidência de perda; se não houver, rode a auditoria técnica e a de GEO e consolide |
| "schema" | `/seo schema` para gerar e validar; a suíte de GEO quando o objetivo é leitura por máquina |
| "a página não aparece" | SEO |
| "aparece e ninguém clica" | AEO |
| "clicam e não convertem" | SXO |
| "a IA não me cita" | GEO — e se ela também erra quem você é, AIO antes |
| "como escrever isso" | a skill editorial, com o formato de resposta que esta skill definiu |

## O que não se promete

- Posição em snippet, citação em gerador e inclusão em base de terceiro **não se compram com técnica**: dependem de decisão de quem está do outro lado.
- Resultado de gerador varia entre sessões e não é reproduzível — toda medição carrega data, consulta e plataforma.
- Nenhuma das cinco camadas compensa produto sem demanda. Antes de otimizar, confirme que existe busca pelo que a página vende.
