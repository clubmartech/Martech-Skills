# YouTube Ads — onde anunciar

Responde uma pergunta só, com profundidade: **onde exatamente este negócio deve veicular anúncio no YouTube?** A saída é uma lista pronta para colar na segmentação por posicionamento de uma campanha de vídeo — canais e vídeos — organizada pelos problemas que o produto resolve.

## 1. Entrada e mercado

Aceite URL da página, descrição em texto ou documento de persona. Entrada vaga demais ("marketing"): faça **uma** pergunta objetiva e siga — nunca abra questionário.

Antes de garimpar, **decida o idioma/mercado** pelo idioma do site, moeda, país de operação e público descrito, e **declare a escolha no início da entrega** ("Mercado mapeado: Brasil / português"). Negócio ambíguo: escolha o principal, diga isso, e ofereça em uma linha rodar um segundo mapa.

## 2. A espinha dorsal: os 5 problemas

Mapeie os **5 principais problemas que o produto resolve**, do ponto de vista de quem sofre — não no vocabulário de quem vende. Cada problema precisa de:

- **nome curto** (5 a 8 palavras)
- **a dor em uma frase, na linguagem do público** ("não sei quanto cobrar e acabo trabalhando de graça")
- **o que a pessoa digita no YouTube** com essa dor — 3 a 5 buscas reais; é daqui que saem as queries

Regras: problemas **distintos entre si** (se dois geram a mesma busca, são um só) · cubra estágios diferentes de consciência, da dor crua à comparação de soluções.

## 3. Garimpo de canais — mínimo 10

Varra pelo menos **três ângulos**: tema central · temas adjacentes (mesma audiência, outro assunto) · temas do "antes" (o que a pessoa consome pouco antes de precisar do produto). Some a **bola de neve**: ao achar um canal forte, procure com quem ele colabora, quem aparece em relacionados e quem o cita — nicho pequeno se revela pela rede, não pela busca direta.

Queries que rendem: `melhores canais do youtube sobre <nicho>` · `youtubers de <nicho> <país>` · `site:youtube.com/@ <nicho>` · `"melhores canais" <nicho> 2026` · `canais do youtube sobre <profissão do público>` · `youtube <ferramenta que o público usa>` · `youtube como começar em <área>`.

**Critérios de corte:**

| Critério | O que checar | Corte |
| --- | --- | --- |
| Aderência | quem assiste é quem compra? | descarte canal grande com audiência genérica |
| Atividade | publicou nos últimos ~6 meses | canal parado só entra com sinalização explícita |
| Porte | classifique em faixa | `<10 mil` · `10–100 mil` · `100 mil–1 mi` · `1 mi+` |
| Idioma e país | bate com o mercado detectado | descarte fora do mercado |
| Formato | vídeo longo, conteúdo original | descarte canal só de Shorts |

**Composição alvo — nunca entregue 10 canais gigantes:**

| Faixa | Quantos | Papel |
| --- | --- | --- |
| Grandes (`1 mi+`) | 2 a 3 | volume de impressão, CPV mais caro |
| Médios (`100 mil–1 mi`) | 4 a 5 | núcleo de custo-benefício |
| Nichados (`10–100 mil`) | 2 a 3 | maior conversão, menor alcance, CPV mais baixo |

**Explique a composição na entrega** — faz parte do valor.

**Justificativa obrigatória:** cada canal leva uma linha de *por que anunciar aqui*, ligando a audiência ao produto. Errado: "canal sobre finanças pessoais". Certo: "audiência que já aceitou que precisa organizar dinheiro, mas ainda faz na planilha — exatamente quem sua ferramenta substitui".

## 4. Garimpo de vídeos — 10 por problema

Queries por problema: `<pergunta literal do público>` · `como resolver <problema>` · `por que <sintoma>` · `<problema> passo a passo` · `erros de <área>` · `site:youtube.com/watch <query>`.

| Critério | Regra |
| --- | --- |
| Coerência | o vídeo é **a resposta** que a pessoa procurou para aquele problema. Vídeo genérico do nicho não entra — já está coberto pelo canal |
| Formato | vídeo longo, não Short (inventário de in-stream mais previsível) |
| Audiência | views **em faixa** (`10 mil`, `50 mil`, `100 mil+`), nunca número exato |
| Canibalização | máximo 2 vídeos do mesmo canal por problema; nenhum vídeo repetido entre problemas |
| Perenidade | evergreen > notícia datada — vídeo que ainda recebe views em 2 anos é placement que continua entregando |

Cada vídeo leva **uma linha** ligando o momento mental de quem assiste ao produto.

## 5. Validação — etapa obrigatória

Sem API, o risco número um é **entregar link que não existe**. Placement inválido no Google Ads é retrabalho na mão do gestor.

Ordem de preferência:

1. **Navegador** — se você garimpou lendo as páginas de resultado do YouTube, os IDs já são reais.
2. **Endpoint público de oEmbed**, sem chave:
 ```
 https://www.youtube.com/oembed?url=<URL-CODIFICADA>&format=json
 ```
 200 + JSON = existe (use o `title` e o `author_name` retornados como fonte de verdade). 404 = descarte e substitua.

**Nunca invente um ID de vídeo.** Se depois da validação sobrar menos de 10 canais ou menos de 10 vídeos num problema, volte ao garimpo. Entregue abaixo da meta só se o nicho realmente não tiver inventário — e **diga isso explicitamente**, em vez de preencher com item fraco.

## 6. Segmentação complementar

Além dos posicionamentos: **15 a 25 palavras-chave** para segmentação por palavra dentro do YouTube, agrupadas pelos 5 problemas · os **tópicos** na nomenclatura da interface do Ads (ex.: `Negócios e setores › Publicidade e marketing`) · **um parágrafo de leitura estratégica**: quando usar posicionamento (controle, alcance menor) vs. palavra/tópico (escala, menos controle), e o que testar primeiro neste caso.

**Público por interesse tem limite de política.** Desde a atualização de 11/11/2026 da política de publicidade personalizada, é vedado segmentar por interesse em categoria de conteúdo proibido na rede do Google ([aviso](https://support.google.com/adspolicy/answer/18873108) · [conteúdo proibido](https://support.google.com/adspolicy/answer/6008942) · [notícia no Club Martech](https://clubmartech.com.br/noticias/google-politica-publicidade-personalizada-novembro/)). Antes de propor segmento personalizado por palavra-chave, URL ou app, confira se ele não é definido por interesse em tema da lista proibida; categoria sensível (saúde, religião etc.) segue a regra própria de segmentação restrita. O aviso não traz data de vigência nem consequência: registre a data e o texto de qualquer notificação no Policy Summary.

## 7. Princípios

- **Link inventado é falha total.** Melhor 8 canais reais que 10 com dois fantasmas.
- **Número que você não mediu vira faixa.**
- **A justificativa é o produto.** Lista de links qualquer um monta; o valor é explicar por que aquela audiência compra.
- **Se o nicho for raso, diga.** Nicho sem inventário no YouTube é achado estratégico — o gestor precisa saber antes de vender a campanha, não depois.
- Nem todo canal ou vídeo está no inventário de anúncios; avise na entrega.

## 8. Demand Gen: Display se controla no grupo de anúncios

A partir da semana de 1º/12/2026, o Display **não pode mais ser desligado no nível da campanha** em Demand Gen: `network_settings.target_content_network = false` passa a dar erro e campanhas existentes com o campo em `false` são migradas para `true`, com o controle empurrado para o grupo de anúncios ([blog de devs do Google Ads, 09/11/2026](https://developers.google.com/ads/blog/posts/2026/11/display-targeting-changes-in-demand-gen)). Na prática:

- A escolha de canais (YouTube in-stream, in-feed, Shorts, Discover, Gmail, Display) é feita **em cada grupo de anúncios**, por controle de canais ou pela estratégia `ALL_OWNED_AND_OPERATED_CHANNELS` (todos os canais próprios do Google, sem Display). O padrão do grupo é sem Display, e o Google diz que a veiculação padrão não muda.
- Grupo que só mirava Display numa campanha com Display desligado vira **pausado** na migração — confira status depois de 1º/12.
- Ao planejar campanha de YouTube em Demand Gen, diga por grupo quais canais entram; quem usa Editor, API ou automação revisa os modelos de criação que mexiam no campo da campanha.
- Auditoria sugerida pelo Google: consulta GAQL dos grupos `DEMAND_GEN` com `channel_strategy` e `selected_channels.*` (no post).
