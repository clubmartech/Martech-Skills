# Ritmo, tempo e zona segura

Abra para contar palavras, dimensionar blocos ou posicionar texto em vertical. **Fonte** de cada número ao lado; o que for heurística da skill está marcado.

## Fala

| Número | Valor | Origem |
| --- | --- | --- |
| Elocução média no português brasileiro (jovens adultos, fala espontânea) | ~130 ppm (≈ 2,2 palavras/s; ≈ 4,2 sílabas/s) | estudos de fonoaudiologia (UnB, UFPB) — ver [fontes](fontes-e-referencias.md) |
| Locução de vídeo "normal" em inglês | 130 ppm; lenta 100; rápida 160 | guia Boords |
| **Padrão desta skill** | **2,5 palavras/s (~150 ppm)**; faixa 2,2–2,8 | heurística: locução de vídeo dinâmico é ligeiramente mais rápida que fala espontânea; mesmo valor que a referência de narração da suíte HyperFrames |
| Teto por bloco | 12–14 palavras | heurística (≈ 5 s × 2,5) |

Conta rápida: **palavras ≈ segundos × 2,5**. 3 s ≈ 7 · 4 s ≈ 10 · 5 s ≈ 12.

Locução humana de ritmo acelerado fica em 2,6–2,8; TTS costuma pedir 5–10% de folga. **Se vai ser TTS, escreva por extenso**: `7 dias` → "sete dias", `R$ 1,9 mi` → "quase dois milhões de reais", `UTM` → "U T M", `site.com.br` → "site ponto com ponto b r".

## Blocos

**Ensaio dos beats críticos:** use locução provisória no ritmo pretendido e um rascunho visual simples. Confira se a palavra de disparo coincide com a entrada do elemento e se o estado permanece legível antes da saída. Se não couber, encurte a fala ou o lettering, ou redistribua o tempo sem quebrar a continuidade. A contagem de palavras é estimativa; sem reprodução, anote que a sincronia não foi conferida. Preserve as três colunas e rode o validador depois dos ajustes.

| Tipo de bloco | Duração | Quando |
| --- | --- | --- |
| Gancho | 2–3 s | sempre o primeiro; mais curto que os demais |
| Padrão | 3–5 s | a maioria; **uma frase, uma mudança visual** |
| Clímax / revelação | 3–4 s | menos palavras (≤ 8) e mais espaço para a imagem respirar |
| Respiro | 3 s | antes de um clímax; frase curta, movimento mínimo |
| CTA | 3–4 s | uma frase, um botão/endereço, sem narração concorrente |

Ritmo de edição de referência: o Vox Borders é citado com **plano médio de ~2 s** (dado de um artigo que não pôde ser conferido na fonte — trate como referência de intensidade, não como alvo). O bloco de 3–5 s da skill tem **várias mudanças de elemento dentro dele** (entrada, ênfase, saída), não uma imagem parada.

## Texto na tela

| Regra | Valor | Origem |
| --- | --- | --- |
| Palavras por tela | ≤ 6 | heurística da skill |
| Tempo mínimo de permanência | ≥ 0,8 s por frase curta; +0,3 s a cada palavra extra | heurística calibrada pelo mínimo de legenda da Netflix (⅚ s) |
| Velocidade de leitura máxima | 17–20 caracteres/s (≈ 13 cps para público misto, BBC) | Netflix Timed Text Style Guide; BBC |
| Duração máxima de um mesmo texto parado | 7 s | Netflix |
| Largura de linha | 2 linhas, 37–42 caracteres (legenda); em tipografia cinética, 1 palavra grande ou 2–3 linhas curtas | convenção de legendagem |

**Texto cinético é lido em "pulsos" (uma palavra por vez) mais rápido que legenda corrida**, mas só se a palavra que entra for a que a voz está dizendo. Texto adiantado da voz estraga o efeito; texto atrasado parece erro.

## Sincronização áudio × visual

- A mudança visual acontece **na sílaba tônica da palavra-chave**, não no começo da frase. Para o roteiro, escreva a palavra-chave em **negrito** na coluna de áudio quando o sincronismo importar.
- O quadro anterior **antecipa** (entra 2–4 frames antes) e a palavra **confirma**. Corte exato na palavra parece atrasado.
- Pausas (silêncio) de 0,3–0,5 s antes do clímax; marque `[pausa]` na coluna de áudio.
- Quem produz depois grava a locução primeiro e **deixa o áudio ditar o tempo da animação** (é o processo declarado da Kurzgesagt); por isso o roteiro precisa ser preciso nas palavras.

## Zona segura em vertical (1080×1920)

Interface da rede cobre parte do quadro. Medidas conservadoras (Instagram Reels; TikTok e Shorts ficam dentro delas):

| Zona | Medida | O que cobre |
| --- | --- | --- |
| Topo | 14% (~270 px) | nome, rótulo de áudio |
| Base | 35% (~670 px) | legenda, áudio, botão seguir |
| Lateral direita (parte baixa) | ~230 px de largura, 40% inferior | curtir, comentar, enviar |
| Laterais | 6% (~65 px) cada | borda de tela |

Núcleo seguro garantido: ~**950 × 980 px** no centro (margem estrita: 1010 × 1280). **Texto e elemento de ação só aí**; fundo e forma grande podem sangrar. TikTok publica a mesma lógica com margens menores (~100 px topo/direita, ~250 px base). Em 16:9, margem de segurança de título de 5% em cada lado.

## Formatos

| Formato | Dimensão | Uso |
| --- | --- | --- |
| Vertical | 1080×1920 (9:16) | Reels, Shorts, TikTok |
| Horizontal | 1920×1080 (16:9) | YouTube, aula, site |
| Quadrado | 1080×1080 | feed, LinkedIn |
| 4:5 | 1080×1350 | feed de imagem (não é vídeo; ver `infograficos`) |

Taxa de quadros: 30 fps padrão; 24 fps se quiser ritmo mais cinematográfico. **Uma escolha deliberada**: animar em 12 quadros por segundo dentro de uma linha do tempo de 24 passa personalidade "feita à mão" (técnica citada em análises do Vox), enquanto o minimalismo Apple pede o oposto — suave, em 60 fps de movimento. Declare qual no roteiro.
