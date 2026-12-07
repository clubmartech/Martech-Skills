# Nota do Rank Math acima de 80 — pauta nova e rodada de melhoria

A nota do Rank Math é uma **lista de verificação on-page**, não uma medida de ranking. Serve para garantir que
nenhum conteúdo sai com keyword fora do título, sem fonte, sem link interno ou sem imagem. O alvo é **81 ou
mais** (faixa "ótimo" do plugin) em todo conteúdo que tem focus keyword, chegando lá **sem** fórmula de clique
e sem encher texto.

Esta referência tem três partes: os critérios e quanto valem (1), como montar uma pauta nova que já nasce
acima de 80 (2) e como rodar a melhoria do que já está publicado, com uma premissa por conteúdo (3).

## 1. Os 20 critérios e o que cada um pede

Pesos do Rank Math 1.0.279, calibrados rodando o analisador do plugin num acervo real de quase 2 mil conteúdos (confira na versão que você usa). A nota é a soma
(máximo 100). **Teto realista sem os itens da última coluna: ~93.**

| Critério | Pts | Passa com | Observação |
|---|---:|---|---|
| Keyword no título SEO | **36** | keyword exata no título SEO | sozinho decide entre "ruim" e "bom" |
| Densidade da keyword | 6 | 1–2,5% (0,4–1% dá 2–3; ≤0,4% ou >3% dá 0) | conta ocorrências da expressão inteira ÷ palavras |
| Imagens/vídeos no conteúdo | 6 | 3+ no corpo pontua integralmente no analisador | Critério do plugin, não meta editorial; respeitar o teto de imagens internas. |
| Tamanho do conteúdo | 8 | 2.500+ palavras (600→2, 1.000→3, 1.500→4, 2.000→5) | aceitar o parcial do formato; ver "não perseguir" |
| Keyword na URL | 5 | keyword no slug | slug publicado não se troca pela nota |
| Links internos | 5 | 1+ link para o próprio site | usar 4–8 em artigo, com âncora descritiva |
| Links externos | 4 | 1+ link externo | para a fonte original |
| Tamanho da URL | 4 | slug curto (até ~75 caracteres da URL) | só em conteúdo novo |
| Keyword nos primeiros 10% | 3 | keyword no 1º parágrafo | |
| Keyword no conteúdo | 3 | keyword ao menos uma vez | |
| Keyword em subtítulos | 3 | keyword em 1 H2 ou H3 | um basta; mais não soma |
| Parágrafos curtos | 3 | nenhum parágrafo acima de ~120 palavras | |
| Título começa com a keyword | 3 | keyword no começo do título SEO | |
| Keyword no alt de imagem | 2 | alt da imagem de destaque com a keyword | o alt descreve a imagem e inclui a keyword |
| Keyword na meta description | 2 | keyword na description | |
| Link externo DoFollow | 2 | ao menos 1 externo sem nofollow | |
| Sumário (TOC) | 2 | bloco de sumário no texto | |
| Número no título | 1 | — | **não perseguir** |
| Sentimento no título | 1 | — | **não perseguir** |
| Uso do Content AI | 5 | — | **não perseguir**: recurso pago, não muda o que o buscador lê |

**Precedência editorial:** não produzir mídia apenas para completar a nota. Para imagens internas, o teto é piso(palavras / 700), contando as existentes, com pelo menos 700 palavras entre inserções. Artigo com cerca de 1.700 palavras admite no máximo duas; aceitar pontuação parcial. Método e composição pertencem a `infograficos`.

**Não perseguir:** número e palavra de emoção no título são fórmula de clique ("7 formas…", "incrível"),
contra o padrão editorial. Tamanho: o formato manda (artigo 1.600–2.100, notícia ~600, verbete curto); só se
cruza uma faixa quando há conteúdo real a acrescentar (exemplo, passo a passo, pergunta frequente). Slug
publicado: trocar para ganhar 5 ou 4 pontos custa redirect e histórico — não compensa.

## 2. A keyword vem antes de tudo

Quase toda nota baixa nasce de keyword mal escolhida, não de texto ruim. Uma keyword que não está no título,
no slug e no 1º parágrafo faz a peça perder 36 + 5 + 3 + 3 + 6 pontos e nenhuma edição de texto compensa.

Regra para escolher:

- **2 a 4 palavras**, o começo do tema do título (o texto antes de ":", "|", "–", "?");
- **natural**: um termo que alguém digita, não o título com as palavras curtas cortadas
  ("Instagram muda logo diz" é resto de título, não keyword);
- **presente no slug, no 1º parágrafo e repetível no texto** sem forçar: 1,2% de um artigo de 1.800 palavras são
  ~22 usos; com keyword de 5 palavras isso fica ilegível, e a keyword está errada;
- **uma por URL**: conferir que nenhum outro conteúdo já usa a mesma (canibalização);
- nunca palavra única genérica ("Compliance", "Testing"), nem fórmula ("como", "guia", "o que é").

## 3. Pauta nova que já nasce acima de 80

Na pauta (antes de escrever), fixar e registrar no frontmatter: keyword, slug e título SEO. Na redação, a peça
precisa sair com:

| Item | Como |
|---|---|
| Título SEO | começa pela keyword, sem número ou emoção forçados |
| Slug | contém a keyword, curto, sem ano |
| Meta description | keyword na 1ª frase, 140–160 caracteres |
| 1º parágrafo | keyword na 1ª ou 2ª frase |
| Subtítulos | keyword (ou a forma exata) em um H2 |
| Densidade | 1–2,5% — em artigo de 1.800 palavras, 18 a 45 usos da expressão inteira |
| Parágrafos | até ~120 palavras; sumário (TOC) no começo |
| Links | 4–8 internos (artigo) com âncora descritiva; 1–2 externos DoFollow para a fonte original |
| Mídia no corpo | Somente itens úteis dentro do teto editorial; não impor três imagens a todos os artigos. |
| Imagem de destaque | alt que descreve a imagem e contém a keyword, 60–125 caracteres |

Somando os itens da tabela, um artigo no tamanho do formato fica entre 85 e 90. Antes de publicar, **medir a
nota** (o analisador do plugin roda no editor ou por um script de recálculo, se você tiver um): se não passar de 80, a premissa
abaixo diz o que falta.

## 4. Rodada de melhoria do publicado — uma premissa por conteúdo

A melhoria não é "subir a nota de todos". É, para cada conteúdo, a **menor lista de ações que o leva a 81**,
na ordem de menor custo, com a keyword e o texto já escritos onde dá. O ciclo:

1. **Auditar** por critério (só leitura): pontos de cada um dos 20 critérios por conteúdo.
2. **Gerar a premissa** de cada conteúdo abaixo de 81: ações ordenadas por custo, cada uma com o ganho e a nota
   projetada depois dela; marca o passo em que chega a 81 (`✓alvo`). Ações de slug aparecem como `[evitar]`.
3. **Aplicar em lote o que é campo** (keyword, título SEO, description, alt): proposta em CSV → aprovação →
   dry-run → 1 → 10 → todos, com log e releitura.
4. **Editar o texto** conteúdo a conteúdo, seguindo a premissa **só até o `✓alvo`**, pela skill de redação;
   texto e imagem gerados passam por revisão humana antes de publicar.
5. **Recalcular a nota** (o plugin não recalcula sozinho quando o campo muda por API) e **auditar de novo**.
   Conteúdo que continua abaixo de 81 volta para o passo 2 com a premissa nova.

### Ordem de custo (a premissa segue esta ordem)

| Custo | Ações |
|---|---|
| 0 — pré-condição | texto vazio ou fora do campo analisado; keyword a rever; página de layout |
| 1 — campo, em lote | keyword no título SEO; título começando pela keyword; description; alt da imagem de destaque |
| 2 — edição curta | keyword no 1º parágrafo, no corpo e num H2; densidade; link interno; fonte externa DoFollow; sumário |
| 3 — edição editorial | quebrar parágrafo longo |
| 4 — produção | imagem de destaque nova; mídia no corpo; texto novo para mudar de faixa de tamanho |
| evitar | trocar slug publicado (keyword na URL, URL longa) |

### Como ler uma premissa

`1. Alt da imagem de destaque: "…" (proposta B2) [+2 → 79] | 2. Densidade: usar "X" mais 15 vez(es)… [+6 → 85] ✓alvo | 3. Mídia no corpo… [+5 → 90]`

- cada passo tem o ganho e a nota projetada acumulada; parar no `✓alvo` — o resto é opcional;
- **"Rever a keyword" no passo 1** quer dizer que a keyword atual está fora do título ou não aparece no texto:
  trocar primeiro e reauditar, porque todos os passos seguintes mudam;
- **pré-condição** (texto vazio, campo fora da análise, página de layout): resolver e reauditar antes de editar;
- densidade com keyword longa já testada sem troca melhor: aceitar ~0,5% (2–3 dos 6 pontos) em vez de repetir
  a expressão até ficar ilegível;
- "teto abaixo" = nem todas as ações sem slug chegam a 81: aceitar a nota ou rever a keyword.

### Tipos que a nota não mede bem

- **Conteúdo com texto em campo personalizado** (construtor de página, campos de CPT): o plugin analisa só o
  `post_content`. Antes de mudar a opção de campos por tipo de post, **simule** (junte o texto do campo ao
  conteúdo e rode o analisador): campo que não usa a keyword não move a nota. Quase sempre o que resolve é uma
  abertura curta no `post_content` começando pela keyword, mais um H2 com ela.
- **Página de layout** (home, vendas, institucional montada no construtor): não editar para a nota; decidir
  entre tirar a focus keyword ou aceitar a nota.
- **Conteúdo com `post_content` vazio**: é defeito de publicação, não de SEO — restaurar a revisão boa antes de
  qualquer outra coisa.

## Guard-rails

Auditar, gerar premissa e montar proposta: livre. Gravar keyword, título, description, alt, conteúdo,
restaurar revisão ou mudar opção do plugin: pergunte antes, com a lista e o lote. Nunca editar texto só para a
nota contra o padrão editorial — se a ação piora a leitura, a nota perde.
