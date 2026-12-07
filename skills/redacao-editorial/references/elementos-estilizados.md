# Elementos Estilizados Padrão — Club Martech

Guia de estilo e marcação para componentes editoriais ricos dentro do contêiner `.cmt-prose` no blog, glossário, notícias e ferramentas. Todos os elementos abaixo possuem regras visuais padronizadas e automáticas, carregadas por um plugin de padrão editorial do site (no nosso caso, um mu-plugin do WordPress). Os valores são os da identidade do Club Martech; troque pelos da sua marca.

---

## 1. Tabelas Comparativas e Analíticas (`table`)

Toda tabela inserida em um artigo é automaticamente envolvida no contêiner acessível `.cmt-table-scroll`, garantindo rolagem horizontal no mobile sem quebrar o layout da página.

### Regras de Marcação

* Use Markdown padrão de tabelas com cabeçalho (`| Coluna 1 | Coluna 2 |`) e linha divisória (`| :--- | :--- |`).
* Todo artigo de blog deve conter **pelo menos 1 tabela comparativa** estruturada.

### Estilo Visual Aplicado

* **Cabeçalho (`th`):** Fundo preto profundo (`#0B0A10`), texto em branco puro (`#FFFFFF`), peso 600, borda inferior de destaque em violeta primário (`2px solid #7B63FF`).
* **Células (`td`):** Espaçamento interno de `14px 18px`, tipografia Work Sans, borda inferior sutil (`#ECEAF4`).
* **Linhas Alternadas (Zebra):** Linhas pares recebem fundo suave `#FBFBFE`.
* **Hover de Leitura:** Ao passar o mouse, a linha ganha realce em violeta ultraclaro (`#F3F0FF`).
* **Contêiner Externo:** Borda arredondada de `12px` (`border-radius: 12px; border: 1px solid #E2E0EE;`) com sombra leve e foco por teclado acessível.

---

## 2. Tooltips Editoriais de Termos Técnicos (`.cmt-tip`)

Explicam termos em inglês, siglas de martech ou jargões de negócio sem interromper a fluidez da leitura.

### Regras de Marcação

```html
<span class="cmt-tip" tabindex="0" data-tip="Explicação concisa do termo técnico entre 60 e 170 caracteres.">termo</span>
```

* **Quantidade:** 4 a 8 por artigo de blog; 2 a 4 por verbete ou notícia.
* **Ocorrência:** Apenas na **primeira** vez em que o termo aparece no texto.
* **Restrições:** Nunca aplicar em títulos H1/H2/H3, tabelas, links ou legendas.

### Estilo Visual Aplicado

* **No Texto:** Sublinhado pontilhado violeta (`text-decoration: underline dotted #7B63FF; text-decoration-thickness: 2px; text-underline-offset: 4px;`), cursor `help`.
* **Card Flutuante (`.cmt-tooltip`):** Fundo preto `#0B0A10`, borda esquerda sólida em violeta (`border-left: 3px solid #7B63FF`), bordas arredondadas `10px`, tipografia Work Sans 14.5px branca e sombra suave com profundidade (`0 10px 30px rgba(0,0,0,0.35)`). Acessível por teclado (Tab + Enter/Espaço) e toque mobile.

---

## 3. Blocos de Código e Monospace (`pre`, `code`)

Para comandos de terminal, scripts de exemplo e parâmetros técnicos.

### Regras de Marcação

* **Código inline:** use crases simples `` `comando` ``.
* **Blocos de código:** use cercas triplas com especificação da linguagem (ex.: ````bash ... ````).

### Estilo Visual Aplicado

* **Inline (`code`):** Pílula em tom lavanda suave (`background: #F0EEFB; color: #4B3C9C; border: 1px solid #E2DFF5; border-radius: 5px; padding: 2px 6px; font-size: 0.875em;`).
* **Bloco (`pre`):** Cartão escuro moderno (`background: #0B0A10; color: #EAE8F2; border-left: 4px solid #7B63FF; border-radius: 12px; padding: 18px 22px;`), com rolagem horizontal independente e proteção de quebra de linha.

---

## 4. Citações e Caixas de Destaque (`blockquote`)

Para enfatizar conclusões-chave, hipóteses analíticas ou citações de mercado.

### Regras de Marcação

```markdown
> Conclusão ou recomendação crítica que sintetiza o aprendizado da seção.
```

### Estilo Visual Aplicado

* Fundo suave `#F9F8FE` com borda lateral esquerda de `4px solid #7B63FF`.
* Cantos arredondados à direita (`border-radius: 0 10px 10px 0`), texto em itálico e cor `#2D274D`.

---

## 5. Listas Ordenadas e Não-Ordenadas (`ul`, `ol`, `li`)

### Estilo Visual Aplicado

* **Listas não-ordenadas (`ul`):** Marcadores circulares com cor violeta oficial (`#7B63FF`).
* **Listas numeradas (`ol`):** Números estilizados em violeta escuro (`#4B3C9C`) com peso 600.
* Espaçamento confortável de `0.65rem` entre itens e altura de linha de `1.7`.

---

## 6. Divisórias Horizontais (`hr`)

Usadas só para separar blocos de conteúdo dentro de uma mesma seção. Todo título H2 e H3 já traz a própria linha ou espaço, então a divisória **não** entra em nenhum destes lugares (no nosso site, um mu-plugin de layout descarta automaticamente, em artigos, verbetes, notícias e demais conteúdos):

* em sequência com outra divisória;
* logo antes ou logo depois de um título H2 ou H3;
* no começo ou no fim do conteúdo.

Na escrita, não insira `<hr />` entre seções nem entre passos com título. Use só quando dois blocos sem título precisam de pausa visual.

### Estilo Visual Aplicado

* Gradiente suave sem linha sólida dura: `background: linear-gradient(90deg, transparent, #7B63FF, transparent); height: 1px; margin: 3rem 0; opacity: 0.6;`.

---

## 7. Seção de Referências e Fontes Primárias (`.cmt-editorial-references`)

Gerada automaticamente no rodapé do artigo a partir de um campo repetidor de fontes (no nosso site, o repeater JetEngine `link-sources`).

### Estilo Visual Aplicado

* Card com borda `#E4E2F0` e acento lateral em violeta (`border-left: 4px solid #7B63FF`), fundo `#FBFBFE` e border-radius `12px`.
* Título institucional: *Consulte as referências na íntegra nos links:*.
* Grid responsivo com links estilizados em `#4B3C9C`, hover em `#7B63FF` e sublinhado refinado.

---

## 8. Marcação dos blocos do Gutenberg (o que o editor aceita)

O corpo gravado no WordPress é feito de blocos nativos. O editor só aceita um bloco quando o HTML gravado é **idêntico** ao que a função `save()` daquele bloco gera a partir dos atributos do comentário ([fonte: `packages/block-library/src/<bloco>/save.js` no repositório do Gutenberg](https://github.com/WordPress/gutenberg/tree/trunk/packages/block-library/src)). Qualquer diferença vira "Este bloco contém conteúdo inesperado ou inválido". O site mostra normal, mas quem abrir o post no editor vê o aviso, e um "Tentar restaurar" mal feito pode apagar conteúdo. Numa varredura do nosso acervo, a maioria dos posts gravados à mão tinha o defeito.

Classes e atributos de exibição (`cmt-img`, `cmt-table`, `tabindex`, `role`, `aria-label` da tabela, `loading`) são acrescentados **na renderização** por um filtro `render_block` do site. Nunca grave no conteúdo o HTML que o site renderiza.

| Bloco | Grave assim | Erro que já apareceu |
| --- | --- | --- |
| `core/image` | `<!-- wp:image {"id":N,"sizeSlug":"full","linkDestination":"none"} -->` + `<figure class="wp-block-image size-full"><img src="…" alt="…" class="wp-image-N"/><figcaption class="wp-element-caption">…</figcaption></figure>` | `width`, `height` ou `loading` no `<img>`; legenda sem `wp-element-caption`. Tamanho só por atributo `width`/`height` no comentário, e aí a figura ganha `is-resized` e o `<img>` um `style` |
| `core/table` | `<figure class="wp-block-table"><table class="has-fixed-layout"><thead><tr><th>…` (`scope` só se estiver nos atributos da célula) | `tabindex`, `role` ou `aria-label` gravados na figura |
| `core/heading` | nível diferente de 2 exige `{"level":3}` no comentário; `<h3 class="wp-block-heading">` | `<h3>` sem `level` (o editor espera `<h2>`); título sem classe; parágrafo dentro do bloco do título |
| `core/list` | `<!-- wp:list {"ordered":true} -->` para `<ol>`; cada item é um bloco `<!-- wp:list-item --><li>…</li><!-- /wp:list-item -->` | `<ol>` sem `ordered`; `<li>` sem o comentário do item |
| `core/quote` | `<blockquote class="wp-block-quote">` com cada parágrafo como bloco `<!-- wp:paragraph -->` dentro | `<p>` solto dentro da citação |
| `core/code` | `<pre class="wp-block-code"><code>…</code></pre>`, com `[` como `&#91;` (o `]` fica literal) | `class="language-…"` no `<code>` |
| `core/separator` | `<!-- wp:separator --><hr class="wp-block-separator has-alpha-channel-opacity"/><!-- /wp:separator -->` | comentário de abertura duplicado ou sem fechamento |
| `core/group`, `core/button` | só pelo editor ou por `wp.blocks.serialize()` (o `style` é serializado num formato próprio: `padding-top`, `has-custom-font-size`) | estilo escrito à mão |

Como garantir:

- **Gerar, não escrever à mão.** Para bloco com atributos, monte a marcação pelo `wp.blocks.serialize(wp.blocks.createBlock(nome, atributos, internos))` numa aba do wp-admin, ou copie de um post salvo pelo editor.
- **Conferir antes de dar por pronto:** numa aba do editor, `wp.blocks.parse(conteúdo)` e checar que todo bloco, inclusive os internos, tem `isValid: true`. O `scripts/validar_conteudo.py` desta skill acusa os padrões da tabela.
- **Corrigir bloco inválido:** recriar com os mesmos atributos (`createBlock`) quando o texto não muda; quando o HTML está fora da estrutura (citação, lista, título, pré-formatado), converter o `originalContent` com `wp.blocks.rawHandler`. Só grave se o texto e as mídias continuarem idênticos ao original, e guarde o conteúdo bruto antes. Em bloco contêiner (lista, grupo, citação) compare o bloco inteiro com os internos, não só o `originalContent`, que vem sem eles. Ao remontar o documento com `wp.blockSerializationDefaultParser`, trecho sem nome de bloco (espaço entre blocos, comentário HTML solto) volta como texto puro: `serializeRawBlock` nele grava `<!-- wp:undefined /-->`, que a guarda de texto não pega. Depois de gravar, procure `wp:undefined` e `core/missing` além do `isValid`.
