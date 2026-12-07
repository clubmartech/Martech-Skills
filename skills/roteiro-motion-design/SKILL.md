---
name: roteiro-motion-design
description: >-
  Escrever roteiros de animação e motion design minimalista de alto impacto (referência Apple, Vox,
  tipografia cinética) em tabela de 3 colunas — tempo em blocos de 3 a 5 s, áudio/narração e direção
  de arte/motion —, com gancho nos 3 primeiros segundos, ritmo áudio×visual sincronizado e retenção.
  Use para "roteiro de animação", "roteiro motion", "roteiro de vídeo animado", "roteiro de reels/shorts",
  "storyboard", "vídeo animado", "tipografia cinética", "explainer", "vídeo promocional", "VSL",
  "transforma essa ideia em vídeo".
  NÃO use para renderizar o vídeo (`hyperframes`), roteiro com apresentador (`roteiro-video`) nem texto
  de post (`redacao-editorial`).
---

# Roteiro de motion design — o áudio e o visual nascem juntos

O roteiro de motion minimalista falha por dois motivos: gancho genérico e imagem que **repete** o que o áudio diz. A saída é sempre uma **tabela de 3 colunas** em que cada linha é um beat — uma ideia, uma frase, um estado visual novo.

## Leitura mínima (não abra mais que isto sem motivo)

| Pedido | Abra |
| --- | --- |
| vídeo curto (≤ 60 s) da marca | a persona e o léxico do guia de marca do seu projeto · `references/frameworks-de-roteiro.md` (só a seção escolhida) · `references/trilha-e-audio.md` (protocolo) |
| **vídeo promocional**: anúncio, oferta, lançamento, VSL, isca | `references/narrativa-de-oferta.md` (Hormozi, Gary Vee, Brunson, Schwartz: estágio de consciência → crença falsa → equação de valor → gancho, história, oferta) — **substitui** o arco padrão e a escolha de framework |
| anúncio que segue um arco já decupado: **isca de conceito** (25–35 s, dado → virada → conceito com nome → CTA) ou **parábola de oferta** (2–3 min, situação cotidiana → diagnóstico → mecanismo → oferta → a parábola volta) | `references/arcos-de-anuncio-decupados.md` — beats com proporção do tempo, direção que funcionou e portões do arco |
| primeira vez na sessão | + `references/exemplos-de-roteiro.md` (calibra o nível de detalhe) |
| dúvida de ritmo, zona segura ou leitura | `references/ritmo-e-tempo.md` |
| dúvida de verbo, transição, tipografia ou fonte de contraste | `references/direcao-de-arte-minimalista.md` |
| a coluna de direção precisa de cor, fonte, componente ou composição **da marca em vídeo** | a spec visual de vídeo da sua marca (um `frame.md`) · para o que a spec não cobre, a skill `hyperframes` (referência `look.md`, que lê o `frame.md` da marca) |
| gancho fraco ou série | `references/gancho-e-retencao.md` |
| **história real animada** (Short de 60–90 s com caso real conferido: tipos de história, fonte antes do roteiro, arco, elenco, biblioteca do estilo, loop final) | `references/historia-real-animada.md` |
| **o que cada beat deve fazer sentir** e como isso vira movimento (emoção, arquétipo, herói, coreografia, proporções) | `references/design-de-movimento.md` — ponte para a skill de design `motion-design`; abre um arquivo dela por pergunta |
| vídeo com **personagem em transformação** (case, história de quem fundou, história real, VSL e anúncio longo; 60 s ou mais): logline, 15 batidas comprimidas à duração, gênero do conflito, imagem inicial × final | `references/salve-o-gato.md` (Snyder; vale no lugar de outra estrutura, nunca somada) |
| escolher o **estilo** do vídeo (oito dialetos vistos em 19 referências, como traduzir para a marca) | `references/estilos-de-referencia.md` |
| estilo de vídeo **feito em código** (HUD, partículas, objeto explicado em 3D, colagem de caderno, pixel art; 17 referências com fichas) | `references/estilos-de-referencia-codigo.md` |
| escolher **uma ação animada** para gancho, demonstração de interface, dado ou explicação por camadas; preparar um piloto HTML | [`references/padroes-de-motion-em-html.md`](references/padroes-de-motion-em-html.md) |
| transição entre cenas, coreografia, ritmo de 30 s, checklist de entrega | `references/transicoes-e-coreografia.md` |
| som: briefing, mapa de efeitos, mix, loudness | skill `acervo-de-midia` (referência de sonoplastia) |
| **canal de destino** (Shorts, Reels, TikTok, LinkedIn, anúncio, LP): chegada, som, primeira tela, zonas, CTA, trilha permitida | skill `producao-de-video` (referência de roteiro por canal) |
| **camadas** da coluna de direção (cenário, câmera virtual, luz, motion, efeito, som): bíblia do vídeo e o que muda por beat | skill `producao-de-video` (referência de camadas de direção) — na coluna Direção, use os rótulos `Câmera:`, `Luz:`, `Cenário:`, `Efeito:` só quando mudam |
| série, campanha ou persona fora da tabela | aí sim o dossiê completo de marca e personas do seu projeto |

Valores da marca e decisões já tomadas ficam no guia de marca do seu projeto. Não releia o que já leu na sessão.

## Roteiro de venda e VSL

VSL é intenção persuasiva; animação, motion e apresentador são modelos audiovisuais. Para venda, combine `references/narrativa-de-oferta.md` com [VSL, transformação e storyboard](references/vsl-transformacao-e-storyboard.md). VSL com apresentador é produzida pela skill `roteiro-video`; VSL animada usa este contrato audiovisual. Uma tabela de cenas não substitui a construção do argumento nem autoriza geração de mídia.

## Contrato de saída (obrigatório)

**1. Cabeçalho** (uma linha, nada de introdução):
`Tese: … · Persona: … · Framework: … · Duração: … · Formato: … · Universo: … · Premissas: …`

**2. Tabela**, exatamente estas colunas:

| Tempo estimado | Áudio / Narração | Direção de arte / Motion |
| --- | --- | --- |
| 0:00–0:03 | frase de gancho | o que aparece, como entra, como sai |

- **Tempo**: blocos de **3 a 5 s**, contíguos. Só o primeiro pode ter 2–3 s.
- **Áudio**: texto **como será gravado**, sem rótulo ("Narrador:"); **números sempre por extenso**; palavra que sincroniza com a imagem em **negrito**; `[pausa]`, `[música: …]`, `[sfx: …]` entre colchetes. Vídeo sem narração: a coluna leva só colchetes e o texto na tela vai na direção.
- **Direção**: elemento → posição/escala → verbo de movimento → easing/duração → saída/transição. Texto que aparece na tela entre aspas.
- As 3 colunas são uma projeção da tabela de cenas completa da skill `producao-de-video`. Mantenha-as (o validador exige); para storyboard ou produção, expanda por lá.

**3. Ficha**: duração e palavras · beats (clímax e respiros) · **trilha nova com 3 candidatos** (título, autor, duração, licença, crédito, link; **BPM: verificar ao ouvir**) e SFX · **checagem** (SUCCESs n/6, princípios STEPPS, limite honesto) · **falta antes de produzir** (dados, assets, destino do CTA, locução) · decisões visuais tomadas (arquétipo de movimento, camadas, fonte de contraste, caixa, flips contados). · **posicionamento**: a ideia sobre a marca (ou sobre a pessoa, no universo pessoal) que este vídeo reforça, em uma linha.

## Escolha de formatos de vídeo

Antes de desenvolver o roteiro, consultar o catálogo de formatos de vídeo da skill `ganchos-de-video`: distinguir narrativa, captação, edição e relação com o público. Selecionar um principal e até dois apoios pela pergunta, evidência e recursos; registrar motivo na ficha. Preservar o contrato de saída desta skill e o modo guia/texto fechado. Formato não comprova resultado nem autoriza inventar experiência, tela ou depoimento.

## Fluxo

1. **Briefing** — ideia, objetivo, **uma persona**, duração, formato, universo. Falta algo → assuma e declare em "Premissas"; no máximo uma pergunta, só se mudar o roteiro inteiro.
2. **Tese em uma frase** — "X parece Y, mas é Z". **Confira o conceito na fonte**: se o pedido traz um conceito trocado, corrija e diga na ficha.
3. **Gancho** (0–3 s) — fórmula de `gancho-e-retencao.md`; quebra o padrão **e** abre a pergunta que o final responde. Varie a fórmula em relação aos últimos vídeos (consulte o histórico de ganchos do projeto).
4. **Framework** — um por vídeo (`frameworks-de-roteiro.md`). Sem escolha clara, o arco padrão é o da tabela de duração abaixo. Se o vídeo segue uma pessoa ou operação real que muda, escolha **Salve o Gato** (`references/salve-o-gato.md`): escreva a logline (quem quer o quê, obstáculo, ironia), o par quer × precisa e o par de imagens abertura × final; as batidas se mapeiam sobre os beats, sem preencher as quinze em vídeo curto.
5. **Áudio primeiro, direção depois** — a imagem **complementa** o áudio, nunca ilustra palavra por palavra. Na direção, **use a spec visual de vídeo da marca** (cores com papel, componentes, composição) e cite o componente pelo nome ("pill", "cartão de slide", "anel tracejado"); o que ela não decide vem da skill `hyperframes` (referência `look.md`).
6. **Design de movimento** — escolha **um arquétipo** para o vídeo e uma **emoção-alvo por beat**; escreva cada célula na ordem *[emoção] herói → verbo e propriedade → easing e duração → reação secundária → saída* (`references/design-de-movimento.md`, que traduz a skill `motion-design` de interface para vídeo).
7. **Hierarquia** — 1–2 beats-clímax (transição grande, som de impacto); os demais mais quietos; um respiro antes do clímax.
8. **Checar** — SUCCESs ≥ 4/6, 2–3 STEPPS, limite honesto ("não adianta X se falta Y"), e as regras 3 e 9 abaixo (o validador não as vê).
9. **Validar** — `python3 scripts/validar_roteiro.py roteiro.md` (aceita a resposta inteira); corrija os erros e leia os avisos.

## Regras que não se negociam

1. **Gancho ≠ saudação nem "você sabia que…".** É a coisa mais específica e verdadeira que se diz em 3 s.
2. **Cada frase troca o estado visual** por **composição** (fundo, escala, posição, forma, corte), não por mais elementos.
3. **No máximo 2 elementos animando ao mesmo tempo**; o resto em stagger. Bloco com 4+ coisas se mexendo = dividir.
4. **Texto na tela ≤ 6 palavras por vez.** A narração fala, o texto crava.
5. **~2,5 palavras/s** (faixa 2,2–2,8); bloco de 4 s ≈ 10 palavras; teto 14. Respiro marcado com `[pausa]` pode ter menos.
6. **Linguagem falada**: verbo, frase curta, zero jargão de brochura.
7. **Easing sempre**; nada de movimento sem motivo.
8. **Poucos graus de liberdade**: cor sólida, traço limpo, espaço negativo, **uma fonte principal + no máximo uma de contraste** (só na palavra-chave ou no clímax). Caixa, emoji e cor extra: o que fizer sentido no contexto.
9. **Segurança e leitura**: texto na zona segura; **cada troca preto↔branco é um clarão, nos dois sentidos** — nunca mais de 3 por segundo.
10. **Dado real, ou exemplo rotulado.** Número factual tem fonte ou vira `[a confirmar: ___]`. Para explicar um conceito, vale **número hipotético**, com "exemplo ilustrativo" na tela e a conta aberta na ficha. Nunca invente estatística de mercado. Dados do negócio: leia na fonte atualizada.
11. **Um vídeo, uma persona**; promessa só do que existe.
12. **Fim com ação ou com a frase que reabre o gancho.** Sem "obrigado por assistir".

## Duração → estrutura (arco padrão)

| Duração | Beats | Palavras | Arco padrão |
| --- | --- | --- | --- |
| 6–10 s | 2–3 | 12–20 | bumper: gancho → produto → CTA (anúncio curto, abertura) |
| 15 s | 4 | 30–38 | gancho → virada → CTA |
| 30 s | 7–8 | 65–75 | gancho → problema → virada → prova → CTA |
| 45 s | 10–11 | 95–110 | pergunta → contexto em pulsos → resposta → CTA |
| 60 s | 13–15 | 125–150 | idem, com 1 respiro no meio |
| 90 s+ | 20+ | 190–225 | capítulos de ~30 s, cada um com mini-gancho |

## Ao fechar o vídeo

Registre trilha, fórmula de gancho e tese num histórico do projeto (planilha ou arquivo). É o que alimenta o rodízio de trilha e a variação de gancho.

## Direção e revisão criativa por modalidade

Especifique por camada trajetória, duração, escala, rotação, oclusão e estado inicial/final. Distinga animação do asset e movimento da câmera. O roteiro descreve intenção; o aceite exige quadros representativos e reprodução do render.

Quando a tarefa exigir direção, continuidade ou avaliação criativa, consulte o guia de habilidades criativas do seu projeto, se houver. Para câmera, luz e gesto, use respectivamente as skills `fotografia`, `iluminacao` e `acao`, apenas quando necessárias.

## Design compartilhado também em vídeo

Aplicar o design visual em vídeo da skill `componentes-visuais-layout` e seus presets onde couber: cores, fonte, geometria, centralização vertical dos textos nos cards, emojis condicionais, grafismos, backgrounds e efeitos. Vídeo acrescenta direção temporal própria: emoção por beat, trajetória, easing, entrada/permanência/saída, continuidade, câmera, luz, áudio e sincronização. Não reduzir vídeo a slides animados nem substituir os verificadores e referências de movimento existentes por regras estáticas. Recompor cada posição; provar legibilidade nos estados e movimento/som por reprodução do MP4.

## Referências

| Se a pergunta é… | Abra |
| --- | --- |
| gancho, retenção, o que a pesquisa mostra | `references/gancho-e-retencao.md` |
| palavras, duração, leitura, zona segura | `references/ritmo-e-tempo.md` |
| verbos, transições, tipografia, fonte de contraste, Apple/Vox/Schiffer, fotossensibilidade | `references/direcao-de-arte-minimalista.md` |
| estrutura (HRR, PAS, AIDA, BAB, Story Spine, StoryBrand, mito→realidade…) e checagem SUCCESs/STEPPS | `references/frameworks-de-roteiro.md` |
| vídeo de venda: consciência, sofisticação, equação de valor, gancho-história-oferta, stack, isca, jab × right hook | `references/narrativa-de-oferta.md` |
| arcos de anúncio decupados (isca de conceito, parábola de oferta): beats, proporção, direção, portões, adaptação | `references/arcos-de-anuncio-decupados.md` |
| trilha, efeitos, bibliotecas livres, licenças, rodízio, BPM, mixagem | `references/trilha-e-audio.md` |
| exemplo completo e antipadrão | `references/exemplos-de-roteiro.md` |
| fontes dos números usados | `references/fontes-e-referencias.md` |
| **design de vídeo da marca**: tokens, componentes, regras de quadro, do's e don'ts | a spec visual de vídeo da sua marca (o `frame.md` que a HyperFrames lê: copie para a raiz do projeto de vídeo) |

## Guard-rails

Escrever é livre; **publicar em nome da marca** exige revisão humana. Referência de estilo é linguagem de movimento, não cópia: nada de logo, asset ou trilha de terceiros. Download de áudio só com aprovação.


## Efeitos de edição e direção elaborada

Para escolher efeitos por função narrativa, consultar o catálogo de efeitos editoriais da skill `producao-de-video`: classificação por assinatura, requisitos, receitas e prova de execução. Não tratar referência nominal como componente pronto. Para campanha, manifesto ou filme conceitual com direção detalhada, aplicar a referência de direção de filmes elaborados da mesma skill, com decupagem, continuidade, câmera, luz, som e piloto. Preservar os formatos de roteiro e portões desta skill; técnica generativa não é requisito automático.
