---
name: email-html
description: >-
  Diagramação HTML de e-mail que sobrevive a Gmail, Outlook e Apple Mail: molde único que gera todos os
  modelos, tabelas e CSS inline, botão em VML, dark mode, preheader, acessibilidade, rodapé de marketing
  × transacional, peso e checklist de envio, e dados estruturados do Gmail (Order, Invoice,
  EventReservation, ParcelDelivery; aba Promoções no e-mail de marketing) com os pré-requisitos de
  autenticação. Use para "monta o HTML do e-mail", "modelo de e-mail", "e-mail transacional",
  "schema do Gmail", "cartão de pedido no Gmail", "o e-mail quebrou no Outlook", "dark mode do e-mail".
  NÃO use para escrever a copy (skill de redação do canal) nem para SPF, DKIM e DMARC (`infra-web`).
---

# HTML de e-mail — um molde, todos os clientes

E-mail não é página web. O Outlook de desktop renderiza com o motor do Word, o Gmail descarta parte do CSS, cada app inverte cores no modo escuro do seu jeito, e nada disso dá erro: a peça só chega torta. Por isso a estrutura vive num **molde único** que gera todos os modelos, e a mudança se faz no molde.

## Regras do molde

1. **Estrutura em tabela, 900 px** (`molde.LARGURA`; contêiner `width:100%; max-width:900px`, largura fixa só no Outlook), `role="presentation"`, `cellpadding/cellspacing/border="0"`; tabela-fantasma `<!--[if mso]>` em volta do contêiner e `PixelsPerInch` 96 no `<head>` (sem isso o Outlook escala tudo a 120 DPI).
2. **CSS inline** em todo elemento; o `<style>` do `<head>` só para reset, media queries e dark mode, que são melhoria e não podem ser necessários.
3. **Botão à prova de Outlook, no centro e antes dos links:** `v:roundrect` em VML dentro de `<!--[if mso]>` e o `<a>` estilizado em `<!--[if !mso]><!-->`. Alvo de toque ≥ 44 px. No máximo 2 CTAs; rótulo diz o ganho. O botão fica **centralizado no meio do contêiner** (`botao()` já centraliza) e vem **antes** de qualquer link, plano B ou nota (`acao()` empilha botão → espaço → o resto).
4. **Nada crítico depende de imagem:** a marca é sempre o **logo oficial** do Club Martech (`logo_adaptavel`/`logo_escuro`, nunca ícone + nome digitado), com `alt` "Club Martech"; informação em texto, imagem com `alt`, ≤ 200 KB cada, ≤ 800 KB no total. Fonte web com fallback seguro.
5. **Modo claro por padrão, escuro automático em duas camadas:** `prefers-color-scheme` e os atributos `[data-ogsc]`/`[data-ogsb]` do Outlook.com; `color-scheme` e `supported-color-schemes` declarados.
6. **Preheader** oculto (até ~90 caracteres) que complementa o assunto; `lang` correto; invólucro `role="article"`; `<title>` = o assunto.
7. **Rodapé único em todos os e-mails** (`rodape()`): logo, identificação, contato, redes e o link **"Defina suas preferências de comunicação"**. A palavra "descadastro" não aparece. O destino muda pelo tipo: marketing usa `[LINK_PREFERENCIAS]` da plataforma de disparo (que precisa permitir sair de tudo); transacional usa `PREFERENCIAS` (mailto para contato@); ferramenta de atendimento com página própria (ex.: Chatwoot, `notification_settings_url`) usa a dela. O motivo do recebimento fica no corpo, logo acima do rodapé (`motivo_envio()`).
8. **Todo título leva o link direto do e-mail, sempre com UTM** (o destino do botão; sem botão, a página do serviço ou o site), e o botão também. Use `com_utm()`: a UTM entra antes do `#`, não duplica e, em variável de modelo cuja consulta não se vê, exige o separador (`sep='?'` ou `'&amp;'`). Os demais links para o próprio site seguem o `padrao-de-utm`; redes sociais, anexo e o endereço do plano B ficam sem UTM. Nenhum dado pessoal em URL.
9. **Peso:** o Gmail corta mensagens grandes (o limite amplamente citado é ~102 KB de HTML); fique bem abaixo.
10. **Markdown nunca chega cru:** texto vindo de sistema, fluxo ou IA passa pelo conversor do molde (`md()`): parágrafo, lista (uma tabela por item), tabela, citação, negrito, código em linha e link viram HTML de e-mail; só o bloco cercado por crases triplas fica literal, como exemplo real de Markdown. Texto puro de terceiros (WordPress, plugins) entra numa moldura que faz o mesmo e mantém o original como parte em texto puro.
11. **Tamanho do corpo pela leitura medida:** o corpo segue o zoom que as pessoas usam ao ler os artigos do site (botões A−/A+ medidos), com piso e teto; sem amostra suficiente, vale o padrão. Cada componente tem seu papel e seu tamanho: rótulo curto em caixa alta, título de uma linha, lead de uma ou duas frases, nota menor, um botão.
12. **Um personagem por e-mail, na cor dele.** Na marca de exemplo, o mascote principal (Marc) em vendas e marketing; um especialista no resto (servidor = Desenvolvedor, dados = Dados, fluxo = Automação, atendimento e conta = Suporte, cobrança = Financeiro). O agente que assina aparece só em texto ("Escrito pelo agente X"), sem segundo avatar. O molde desenha em roxo e `recolorir()` troca, no HTML final, faixa, rótulo, botão, fios e fundo claro pela cor do personagem (`COR_PERSONAGEM`); o texto do botão vira preto quando a cor é clara demais para branco. Dois personagens no mesmo e-mail é erro (`ValueError`). Sistema que monta o e-mail em tempo de execução (atendimento, login, financeiro, CMS) recolore igual, com `paleta_strtr()`.
    **O estado aparece na pose, não num selo:** caiu/alerta, atenção, erro, voltou/resolvido, segurança e chave têm pose própria (`CASO_TIPO`/`CASOS_PRONTOS`), com o símbolo dentro da cena (na tela, no tablet, na prancheta, na mão). Ícone solto colado por cima da imagem não serve. Pose nova: gere, recorte e faça a versão de 320 px antes de hospedar. Imagem em **PNG com fundo transparente** (o Outlook não mostra WebP); ela abre a peça e não substitui texto.
    **Visual do design system da marca:** o molde segue os tokens do design system das ferramentas: borda neutra `#E2E8F0` no claro e `#2F2662` no escuro (nada de linha roxa), cartão `#0F0C1F` no escuro, raio 12 e respiro 20 no cartão, texto `#1E293B` no claro e `#EEF0F6` no escuro, botão primário `#6A4FFF` com texto branco (na cor do personagem fora do roxo), sobretítulo 10,5 px e título 26 px. Tokens `BD`, `TX`, `BTN` no `molde.py`; vale também para o modelo de newsletter e para todos os modelos do catálogo.
13. **Curto por colunas, sem cortar conteúdo:** abertura em duas colunas (`heroi`: ilustração ao lado do rótulo, do título com link e do texto), dados curtos em grade (`grade`), botão com o plano B ou a nota ao lado (`acao`), "o que fazer" ao lado do botão, versões de idioma lado a lado, rodapé em duas colunas. Tudo empilha abaixo de 640 px. Reorganizar nunca tira texto: compare o texto visível antes e depois.
14. **Remetente pela finalidade:**

    | Remetente | Usado em |
    | --- | --- |
    | `vendas@` | lead, cupom e brinde da roleta |
    | `marketing@` | conteúdo e notícias |
    | `suporte@` | conta, login, atendimento, área do aluno, "Sua conta" e "Privacidade" do CMS |
    | `financeiro@` | invoice, contrato e login do sistema financeiro |
    | `server@` | alertas de servidor (monitoramento, avisos) e qualquer outro aviso de sistema |
    | `contato@` | respostas e preferências |

    O remetente sai exatamente do endereço da finalidade. Servidores próprios podem enviar por um relay SMTP autenticado com o `From:` certo; no CMS, quando o SMTP autentica como uma conta só, cadastre cada endereço como alias permitido. Confira cada alias em envio real: `From:` preservado e DKIM e DMARC aprovados.

## Dados estruturados (Gmail)

**Schema certo para cada componente** (o `montar()` aplica o padrão sozinho com `ld_padrao`; o resto se passa em `jsonld`/`jsonld_bruto`):

| Componente | Schema | Função do molde |
| --- | --- | --- |
| botão de ação (acessar, confirmar, abrir) | EmailMessage + ViewAction | `ld_ver` |
| cupom, oferta, código de desconto | DiscountOffer + PromotionCard (aba Promoções, chip "copiar código") | `ld_oferta` |
| fatura, invoice | Invoice | `ld_fatura` |
| evento presencial | EventReservation | `ld_evento` |
| evento online | sem schema: convite `.ics` | — |
| código de uso único (OTP) | sem schema: bloco de copiar | `codigo_copiar` |

O JSON-LD vai num `<script>`, onde `&amp;` não é decodificado: a URL vai com `&` cru (`ld_script` resolve), e `</` vira `<\/`. Em modelo de plataforma, use a variável dela: Liquid (`{{ action_url }}`), FreeMarker (`?json_string`) ou URL fixa do produto quando a variável não cabe em JSON (Go template do GoTrue, ERB do Devise).

- **Ações e cartões (Order, Invoice, EventReservation, ParcelDelivery, ViewAction) só em e-mail transacional.** O Google veta em e-mail promocional em massa.
- O JSON-LD só aparece com **DKIM ou SPF alinhados ao `From:`, remetente fixo, volume e registro com o Google**. Antes disso, é inofensivo e testável enviando de uma conta Gmail para ela mesma.
- Os valores do JSON-LD **batem com o corpo** (número, valor, data); data em ISO 8601 com fuso.
- **Evento online não tem schema que sirva:** EventReservation exige endereço físico completo. Inventar endereço é alucinação; use convite `.ics`.
- **E-mail de marketing** usa as anotações da aba Promoções (`PromotionCard`, `DiscountOffer`), sem registro, só em contas pessoais.

Propriedades obrigatórias, exemplos e a quem cada tipo serve: [`references/schemas-gmail.md`](references/schemas-gmail.md).

## Processo

1. **Tipo primeiro:** marketing ou transacional. Decide rodapé, schema e mídia da UTM.
2. **Copy pronta** vem da skill de redação do canal; aqui só entra estrutura.
3. **Modelo do molde**, nunca HTML do zero. Mudou a estrutura? Edite o gerador e regenere todos: `python3 scripts/gerar_modelos.py [pasta]` grava os modelos e a `galeria.html` (padrão: `saida/`). Troque antes os dados de exemplo do `molde.py` (marca, contatos, assinatura) pelos seus.
4. **Preencha as variáveis** pelas da plataforma de disparo, com fallback; gere os links com o validador de UTM do projeto.
5. **Valide, conteúdo primeiro e técnica depois.** Conteúdo: o texto visível está inteiro (antes × depois), nada cortado, hierarquia rótulo → título → texto → ação, título com link, tom da marca. Técnica: nenhum Markdown cru nem variável sobrando, todo título e botão com UTM, ilustração em PNG transparente, logo oficial, 900 px no desktop e coluna única no celular sem rolagem lateral, modo escuro, botão em VML, tags balanceadas, JSON-LD com os obrigatórios, peso.
6. **Teste** em Gmail, Outlook (desktop e web), Apple Mail e celular antes do disparo.

## Referências

| Se a pergunta é… | Abra |
| --- | --- |
| propriedades obrigatórias, exemplo e uso de cada schema; requisitos de registro do Gmail | [`references/schemas-gmail.md`](references/schemas-gmail.md) |


## Guard-rails

Montar, gerar e validar modelo: livre. Disparar para a base, cadastrar remetente no Google ou mudar DNS: pergunte antes. Texto gerado por IA passa por revisão humana antes do envio.
