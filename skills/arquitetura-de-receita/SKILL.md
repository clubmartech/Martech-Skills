---
name: arquitetura-de-receita
description: >-
  Checa se portfólio, canais, mecanismos de venda e unit economics formam um sistema — e refaz a
  conta da campanha com custo de venda, comissão, taxa, refund, inadimplência e imposto. Use para
  "ROAS X mas não sobra", "vale a pena esse canal", "CAC alto", "escada de produtos", "qual oferta
  é a principal", "quanto sobra de verdade", "LTV", "margem por produto", "oferta de entrada". NÃO
  use para escrever a oferta e a copy (`offers`, `copywriting`), definir preço de mercado
  (`pricing`), operar a mídia (`ads`), listar que números levantar (`exigencia-de-evidencia`) nem
  projetar verba e ROAS de PPC (`google-ads-ppc-math`).
---

# Arquitetura de receita — a conta que o ROAS não mostra

Esta skill existe sozinha porque aqui mora o erro mais caro do mercado digital:

> **Estratégias de marketing que aparentam funcionar, mas deixam de fazer sentido quando você inclui custo de venda, entrega, comissão, refund e inadimplência.**

ROAS 3 no gerenciador é uma frase sobre a plataforma, não sobre o negócio. A frase sobre o negócio aparece depois de subtrair tudo o que sai antes de o dinheiro virar seu — e aí a mesma campanha pode estar destruindo caixa.

O segundo erro, menos visível e igualmente caro: **portfólio, canais e mecanismos que surgiram como iniciativas independentes ao longo do tempo** e nunca foram desenhados como sistema. Cada produto reconstrói sua audiência, seu funil e sua máquina do zero; os ativos morrem junto com a campanha; nada alimenta nada.

## A conta, na ordem

Refaça sempre por **unidade vendida**, nunca só no agregado:

```
 Preço cheio
− desconto / cupom médio
= Receita bruta realizada
− taxa de plataforma / gateway (a do contrato; sem contrato, [PENDENTE DE CONFIRMAÇÃO])
− comissão (afiliado, vendedor, parceiro)
− chargeback + refund (use a taxa real dos últimos 6 meses, não a esperada)
− inadimplência do parcelado (só para recorrência e boleto/carnê)
− imposto sobre a receita (regime e anexo reais — confirme com o contador)
= Receita líquida
− custo de entrega por cliente (suporte, plataforma, hora de gente, material)
= Margem de contribuição por unidade
− CAC (mídia + produção + ferramenta, dividido pelas vendas que ela realmente gerou)
= Sobra por venda
```

Quatro leituras que só existem depois dessa conta:

| Indicador | Pergunta | Armadilha |
| --- | --- | --- |
| **Margem de contribuição** | quanto sobra por venda antes de mídia? | margem média esconde o produto que dá prejuízo |
| **LTV ÷ CAC** | a relação se sustenta? | 3:1 é heurística, não lei — e não vale nada sem payback |
| **Payback de CAC** | em quantos meses o cliente se paga? | 3:1 com payback de 14 meses quebra o caixa |
| **Sobra por venda** | a campanha fecha? | ROAS positivo com sobra negativa é o caso clássico |

Para curso e infoproduto a regra prática é dura: **o CAC precisa se pagar na primeira compra**, ou precisa existir uma segunda compra desenhada, medida e com taxa conhecida. "Depois a gente monetiza" sem número é crédito que o caixa está dando sem saber.

## As quatro camadas, e a única pergunta que liga todas

### 1. Portfólio — cada oferta tem um papel?

| Papel | O que a oferta faz | Sinal de que falta |
| --- | --- | --- |
| **Aquisição** | traz comprador novo, geralmente com margem menor | toda venda exige lead frio novo |
| **Monetização** | carrega a receita | a empresa depende de um único produto |
| **Ascensão** | próximo passo lógico de quem já comprou | depois da primeira compra, não há próximo passo |
| **Recorrência / retenção** | receita que não precisa ser reconquistada | receita reinicia do zero todo mês |

Perguntas: existe **uma** oferta tentando atender públicos em momentos e maturidades diferentes? Existem ofertas que faturam mas não exercem papel nenhum? O portfólio ficou complexo demais para o tamanho atual da empresa? Está claro qual papel cada oferta exerce?

### 2. Canais — a aquisição é sistema ou aposta?

Concentração (poucos canais, poucas fontes), descoberta (conteúdo que alcança quem não conhece a marca × conteúdo que só fala com quem já acompanha), audiência própria (o que da atenção vira lead, lista, comunidade, CRM), volume (gera demanda nova compatível com a meta ou só quando está vendendo?) e **qualidade** (o canal barato traz comprador ruim?).

A pergunta que resume: **o marketing traz o público que o restante da arquitetura consegue monetizar?**

### 3. Mecanismo de venda — é adequado ao que se vende?

Depende de um único mecanismo? O mecanismo é adequado ao ticket, à complexidade da decisão e ao nível de consciência? Está vendendo como commodity algo que exige diagnóstico e confiança — ou montou processo comercial caro para algo que se venderia sozinho? Existe combinação entre venda automática, assistida e comercial? A conversão depende excessivamente do fundador?

### 4. Integração — o teste final

- Cada produto reconstrói audiência, funil e máquina do zero?
- Os ativos criados para vender um produto fortalecem as outras ofertas ou morrem com a campanha?
- Marketing sabe quais produtos a empresa mais precisa vender? Produto sabe que cliente marketing traz? Vendas devolve objeção e qualidade de lead?
- A melhor oferta de entrada conduz naturalmente a alguma monetização posterior?
- Os produtos de maior valor recebem demanda suficiente?
- Capacidade comercial compatível com o volume de oportunidades? Capacidade de entrega compatível com o que marketing e vendas colocam para dentro?
- Muitos compradores entrando e nenhuma estratégia clara de ascensão, recompra ou retenção?

## Formato da saída

```markdown
## A conta, por unidade
| Linha | Valor | Fonte | Confiança |
|---|---|---|---|
<da receita bruta à sobra por venda; marque cada linha estimada>

**Sobra por venda:** <R$> · **LTV ÷ CAC:** <x> · **Payback:** <meses>

## O portfólio por papel
| Oferta | Papel | Ticket | Margem de contribuição | Volume | Observação |

## Onde a arquitetura não fecha
<Os pontos em que uma camada não alimenta a outra, com a evidência de cada um.>

## O que muda a conta
<A variável mais sensível: se ela mudar X%, a sobra vira negativa.>

## O que falta medir
<As linhas estimadas que precisam virar número real, e onde buscar.>
```

## Calibragem

**Nunca entregue a conta só no agregado.** O agregado esconde exatamente o produto e o canal que dão prejuízo.

**Marque o que é estimativa.** Linha sem fonte sai marcada como estimativa, e a sobra final herda a incerteza da pior linha.

**Não use benchmark de mercado como se fosse dado do usuário.** Taxa de plataforma, refund e imposto variam por contrato, produto e regime. Quando usar referência externa, diga que é referência — e mande confirmar.

**Imposto e regime vão ao contador.** Reforma tributária em transição mexe em base e crédito — a skill levanta a pergunta, não responde por ele. Cronograma e alíquotas vigentes ficam no mapa dos cinco grupos da skill `varredura-de-gargalos`, quando você a tiver, ou na fonte oficial da Receita Federal.

## Procedimento complementar

Quando precisar reconciliar venda, faturamento, reconhecimento e recebimento, use a [ficha operacional](references/reconciliacao-venda-caixa.md). Carregue apenas neste caso; os princípios e as políticas existentes continuam nas suas fontes.

## Guard-rails

Analisar e recomendar: livre. **Não invente linha da conta**: taxa, refund e imposto sem fonte saem como estimativa declarada. Nada aqui é orientação contábil, tributária ou de investimento. Alterar preço, encerrar oferta ou mexer em campanha em produção é ação externa — pergunte antes.
