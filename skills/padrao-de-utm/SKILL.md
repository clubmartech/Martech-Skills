---
name: padrao-de-utm
description: >-
  Padrão único de UTM para toda comunicação que leva tráfego ao site: origem e mídia que o GA4
  reconhece (canal previsto antes de publicar), campanha por ação com padrão de nome, conteúdo pela
  posição do link, normalização (minúsculas, hífen, sem acento), nunca UTM em link interno, nunca
  dado pessoal, e registro de cada link por ação. Use para "gera a UTM", "link com UTM", "qual
  utm_source", "padroniza as UTMs", "UTM da newsletter", "UTM da campanha", "esse link está certo?",
  "por que caiu em Unassigned", "registro de campanhas". NÃO use para implementar tag ou evento
  (`dados-e-metricas`) nem para atribuição e relatório de performance (`dados-e-metricas`).
---

# Padrão de UTM — um link, uma ação, um canal previsto

UTM inconsistente não dá erro: dá **relatório errado em silêncio**. `email-marketing` em vez de `email`, `meta-ads` em vez de `facebook`, `Black_Friday` em uma peça e `black-friday` em outra — cada variação vira uma linha separada ou cai em "Unassigned" no GA4, e ninguém percebe até a decisão de verba sair torta. Este padrão existe para que a mesma ação, em qualquer canal, chegue ao analytics com os mesmos valores.

## As cinco regras

1. **`utm_source` é a plataforma onde o clique acontece, com o nome que o GA4 reconhece** (`google`, `facebook`, `instagram`, `linkedin`, `youtube`, `twitter`, `tiktok`, `whatsapp`, `email` para e-mail próprio). Nunca `plataforma-ads` (`google-ads`, `meta-ads`): o GA4 não conhece esses nomes e o tráfego cai em "Paid Other". O nome da ferramenta de disparo (ESP) só entra como origem quando a mídia for `email`.
2. **`utm_medium` é o tipo de tráfego, no vocabulário do GA4** (`cpc`, `paid-social`, `paid-video`, `display`, `social`, `organic`, `referral`, `newsletter`/`automacao`/`transacional`/`promocional` com origem `email`). Mídia que é nome de plataforma (`whatsapp`, `github`) é legado: não classifica.
3. **`utm_campaign` é a ação, e a mesma ação usa a mesma campanha em todos os canais.** Pontual: `aaaa-mm-<acao>`. Perene: `perene-<acao>`. Série recorrente: `<serie>-aaaa-mm-dd`. Evite `shop`, `shopping` e `cross-network` no nome: o GA4 usa essas palavras para mudar o canal.
4. **`utm_content` é onde o link está dentro da peça** (`botao-principal`, `link-texto`, `rodape`, `link-bio`, `descricao`), com sufixo `-a`/`-b` em teste A/B. **`utm_term`** só para palavra-chave de busca paga ou segmento de público (`seg-<slug>`).
5. **Texto normalizado:** minúsculas, sem acento, hífen no lugar de espaço e underscore, só `[a-z0-9-]`.

## O que nunca fazer

- **Nunca UTM em link interno** (do site para o próprio site). No GA4 isso abre uma sessão nova e apaga a origem real de quem chegou. Clique interno se mede por evento, não por UTM.
- **Nunca dado pessoal em UTM** (nome, e-mail, telefone, ID de cliente): a URL fica em histórico, log e analytics de terceiros.
- **Nunca inventar origem ou mídia fora da biblioteca.** Faltou combinação? Proponha a inclusão na biblioteca, com o canal previsto do GA4, antes de usar.
- **Nunca reescrever a campanha de uma ação já em curso.** Errou o nome? Corrija para frente e registre o de-para.
- Em mídia paga com autoatribuição (ex.: `gclid` do Google Ads), a UTM manual é ignorada pela própria plataforma: vale para link fora do anúncio.
- **Nunca variar origem ou mídia de anúncio cujo custo é importado no analytics.** A importação junta custo e sessão por origem + mídia + data, com maiúsculas contando: valor fora do cadastrado deixa o custo sem sessão, em silêncio. Desligue a UTM automática da plataforma quando ela gravar outro valor. Os valores usados no exemplo estão em `importacao_custo_ga4`, no arquivo `references/combinacoes.json`.

## Processo

1. **Identifique a ação** e confira se ela já tem campanha registrada. Tem → reuse o mesmo valor. Não tem → crie pelo padrão da regra 3 e registre.
2. **Para cada canal da ação**, pegue o par origem + mídia da biblioteca do projeto (não do zero) e confira o **canal previsto do GA4**. Se o previsto não é o canal que a ação quer medir, troque a mídia — não aceite "Unassigned" nem "Paid Other" sem motivo escrito.
3. **Para cada link da peça**, defina o `utm_content` pela posição.
4. **Gere** pelo gerador ou validador do projeto (normaliza e recusa combinação fora da biblioteca), nunca à mão.
5. **Registre** cada URL final no registro de campanhas antes de publicar: data, ação, canal, origem, mídia, conteúdo, destino, URL final, canal previsto, onde foi usada.
6. **Valide a peça pronta**: todo link externo para o site tem UTM do padrão; nenhum link interno tem UTM.

## Referências

| Se a pergunta é… | Abra |
| --- | --- |
| quais pares origem + mídia cada canal do projeto usa e qual canal do GA4 cada um gera | [`references/combinacoes.json`](references/combinacoes.json) |
| lista completa de mídias, origens e conteúdos aceitos, com o canal previsto do GA4 | [`references/biblioteca-utm.json`](references/biblioteca-utm.json) |


## Guard-rails

Gerar, validar e propor combinação: livre. Mudar a biblioteca do gerador publicado ou o registro de uma campanha já ativa: pergunte antes. Nunca coloque dado pessoal em parâmetro de URL.
