---
name: stack-martech
description: >-
  Fundamentos de MarTech: categorias e verticais, arquitetura de stack, escolha e troca de
  ferramenta na ordem que evita erro (job → o que já existe → categoria → integração → quem opera
  → custo de saída → marca), avaliação de vendor com fonte datada, sobreposição e custo de stack,
  o lugar de CDP, CRM, CMS, automação e BI. Usa base de vendors quando houver. Use para "que ferramenta
  usar para", "vale trocar o X", "monta o stack", "landscape", "avaliar fornecedor", "build
  vs buy", "duas ferramentas para a mesma coisa", "quanto custa esse stack". NÃO use para operar
  ferramenta já escolhida (`site-wordpress`, `automacoes-integracoes`), RFP e contrato
  (`vendor-evaluation`) nem o artigo (`redacao-editorial`).
---

# Stack MarTech — decidir com contexto, não por catálogo

Ferramenta não resolve problema de sistema: quem escolhe stack sem entender categoria, integração e operação compra sobreposição e dívida. A recomendação sai de **base própria e relatório datado** — o mercado muda de nome e de dono a cada trimestre.

## A base de vendors: censo, não ranking

Uma base grande de fornecedores por subcategoria responde "quem existe nessa categoria" e "a categoria é fragmentada ou consolidada" — nunca "qual é a melhor". Número de avaliações mede popularidade e idade, não adequação. Se você tiver uma base assim (por exemplo, a exportação de um diretório de software), consulte por subcategoria exata com script; não abra o arquivo inteiro. Antes, confira quais campos estão preenchidos e quais colunas estão trocadas ou vazias: ordenar por um campo vazio produz um ranking falso.

## Como recomendar — a ordem que evita erro

1. **Nomeie o job, não a ferramenta.** "Precisamos de um CDP" quase sempre significa "não conseguimos unir dado de duas fontes".
2. **Cheque o que já existe no stack.** A ferramenta que resolve muitas vezes já está paga. Sobreposição é o custo invisível mais comum.
3. **Categoria antes de marca.** Fragmentada → escolha por integração e custo de saída; consolidada → por adequação de recurso.
4. **Integração é requisito, não bônus.** API documentada? webhook? conector nativo? template pronto na sua ferramenta de automação? Ferramenta sem saída de dados é dívida.
5. **Quem opera.** Sem resposta clara para "quem mexe nisso toda semana", a recomendação é não comprar.
6. **Custo de saída.** Exportação, portabilidade, contrato. O barato de entrar costuma ser o caro de sair. Inclui mudança de dono do fornecedor (aquisição muda preço, roadmap e suporte).
7. **Só então compare marcas** — com fonte datada.

Entregável: ferramenta · categoria · resolve qual job · integra com · custo estimado · quem opera · custo de saída · veredito. Termine sempre com **a opção de não comprar nada** avaliada explicitamente. Antes de sugerir ferramenta nova, pergunte se a lacuna é de ferramenta ou de operação.

## Relatórios de mercado

Cite com ano; dado de mais de um ano se confirma antes de publicar. Tamanho e evolução do ecossistema, maturidade de operações, habilidades exigidas, adoção e abandono de recurso, reorganização de time — mantenha uma lista própria de relatórios, com ano e link.

## Guard-rails

Pesquisar, comparar e recomendar: livre. Contratar, assinar, instalar plugin ou conectar credencial de produção: pergunte uma vez antes. Não envie dado do acervo para ferramenta em avaliação.
