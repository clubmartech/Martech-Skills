---
name: pesquisa-de-mercado
description: >-
  Roteiro de pesquisa de mercado — tamanho, público, concorrência, oportunidades, riscos — que
  orquestra as skills instaladas em vez de refazê-las, exige fonte e data em cada número,
  separa estimativa de medição, usa fontes brasileiras e o acervo primeiro. Modos completo e
  rápido. Use para "pesquisa de mercado", "estudo de mercado", "vale a pena entrar
  nesse nicho", "esse mercado tem tamanho", "como está a concorrência desse mercado", "valida essa
  ideia", "tem demanda". NÃO use para uma peça só (`market-sizing`,
  `competitor-profiling`, `user-personas`), para delegar a pesquisa como trabalho isolado (agente
  `pesquisador-de-mercado`) nem para gargalo de operação (`varredura-de-gargalos`).
---

# Pesquisa de mercado — o roteiro que amarra o que já está instalado

As skills da tabela abaixo fazem, cada uma, um pedaço da pesquisa de mercado. O que faltava era a ordem: o que se pergunta primeiro, o que cada peça responde, e onde o trabalho para.

Esta skill é **roteiro, não executor**. Ela não refaz TAM, nem matriz de concorrente, nem persona — ela chama quem já faz, na ordem certa, e impõe duas coisas que nenhuma delas impõe sozinha: **fonte com data em cada número** e **fonte brasileira primeiro**.

## Antes de começar: a pergunta que define o escopo

> **Qual decisão depende desta pesquisa, e quando ela precisa ser tomada?**

"Entender o mercado" produz relatório; "decidir se lanço uma formação de dados para agência em março" produz recorte. Se o usuário não souber responder, ajude a formular — e escolha o modo:

| Modo | Quando | Entrega |
| --- | --- | --- |
| **Rápido** | decisão em dias, ou validação inicial de ideia | 1 página: tamanho, 3 concorrentes, público, maior oportunidade, maior risco |
| **Completo** | entrada em mercado, lançamento, investimento relevante | as 5 fases, com relatório e plano de validação |

Não rode o completo quando o rápido resolve. Pesquisa longa para decisão pequena é a versão analítica de otimizar peça isolada.

## As cinco fases — e quem executa cada uma

| Fase | O que responde | Skill que faz o trabalho |
| --- | --- | --- |
| **1. Mercado** | tamanho (TAM/SAM/SOM), crescimento, segmentos, tendências, regulação | `market-sizing`, `market-segments` · `pestle-analysis` para o ambiente |
| **2. Público** | quem compra, por quê, o que trava a compra | `user-personas`, `user-segmentation`, `customer-journey-map` · a skill de síntese de pesquisa quando houver material qualitativo real |
| **3. Concorrência** | quem lidera, como se posiciona, onde estão as lacunas | `competitor-analysis`, `competitor-profiling` · `porters-five-forces` para a estrutura do setor |
| **4. Oportunidades** | onde há espaço e o que o justifica | `swot-analysis`, `ansoff-matrix`, `value-proposition` |
| **5. Riscos** | o que impede, o que muda o cenário | `pestle-analysis`, `porters-five-forces` · `simulacao-de-consequencia` para o efeito da entrada na operação atual |

Seu trabalho aqui é **sequenciar, cobrar evidência e consolidar** — não reescrever o que essas skills entregam.

Se a skill indicada não estiver instalada nesta máquina, execute a fase inline com a mesma régua de evidência e diga que fez assim.

## Fontes: a ordem que evita o erro caro

**Acervo próprio → fontes públicas do país do recorte → fontes internacionais pagas.** Nessa ordem, sempre.

Começar por relatório internacional pago é o erro clássico: dado global, em dólar, com recorte que não descreve o mercado que se está dimensionando. O que o projeto já tem — mapa de palavras-chave com volume, base de concorrentes, relatórios coletados, o próprio web analytics — é primário, é grátis e descreve exatamente o público de quem pergunta.

A lista completa, por camada, e as regras de cada uma: [`references/fontes-de-dados.md`](references/fontes-de-dados.md). **Leia antes de sair pesquisando.** Para ler vídeo, fórum ou rede social (YouTube, Reddit, X, LinkedIn) por via permitida, siga a ordem de leitura por plataforma da skill `sintese-de-pesquisa`: fonte que exige login ou bloqueia fica `falhou`, não vira "ninguém fala disso".

## Disciplina de evidência

Mesma régua da skill `exigencia-de-evidencia`, aplicada a dado de mercado:

**Todo número carrega fonte, ano e recorte geográfico.** "Mercado de R$ 12 bi" não vale nada; "R$ 12 bi, Brasil, 2025, ABComm, inclui marketplace" vale.

**Distinga o que é medido do que é projetado.** CAGR é projeção de alguém, com premissa que quase nunca aparece. Diga "projeção da consultoria X", não "o mercado vai crescer".

**Dado com mais de 2 anos entra marcado.** Em digital, dois anos mudam o cenário inteiro. Se só existe dado velho, isso é um achado: o mercado é pouco medido.

**Duas fontes independentes ou um número só.** Quando as duas divergem, **preserve a divergência** e diminua a confiança — não escolha a que agrada.

**Não converta estimativa em precisão.** "Entre R$ 2 bi e R$ 5 bi" é honesto; "R$ 3,4 bi" derivado dele é invenção com casa decimal.

**Marque o que não foi encontrado.** A seção de lacuna é a que separa pesquisa de teatro de pesquisa.

## Formato da entrega

O modelo completo do relatório — com as tabelas de mercado, público, concorrência, oportunidade e risco — está em [`references/formato-do-relatorio.md`](references/formato-do-relatorio.md). Leia antes de escrever.

No **modo rápido**, entregue só isto, em uma página:

1. **Tamanho** — TAM/SAM com fonte e ano, e o grau de confiança
2. **Três concorrentes** — quem lidera e como cada um se posiciona
3. **Público** — quem compra e qual o gatilho de compra
4. **A maior oportunidade** — uma, com o porquê
5. **O maior risco** — um, com o que o tornaria real

E feche com **o que você faria antes de decidir** — duas ou três verificações executáveis em uma semana.

## Calibragem

**Lidere com a leitura, sustente com o dado.** Tabela sem interpretação é planilha; interpretação sem tabela é opinião.

**Não confunda interesse com mercado.** Volume de busca alto e disposição a pagar baixa é o padrão de "público gosta do assunto, mas não compra solução" — está no grupo 1 da skill `varredura-de-gargalos`, e é o erro mais comum em infoproduto.

**Concorrente não é só quem vende o mesmo.** Inclua a alternativa gratuita, o "fazer na mão" e o não fazer nada. Em educação, o concorrente real costuma ser o YouTube e o próprio tempo da pessoa.

**Pesquisa de mercado não decide.** Ela reduz incerteza. A decisão volta para a skill de análise crítica e modelos mentais e, se for grande, passa pela skill `simulacao-de-consequencia`.


## Guard-rails

Pesquisar e recomendar: livre. **Não invente número, fonte ou URL** — se não encontrou, a seção de lacuna diz isso. Não copie trecho longo de relatório pago: cite, resuma e aponte a fonte. Dado de pessoa coletado em pesquisa segue a skill de governança e privacidade. Nada aqui é recomendação de investimento.
