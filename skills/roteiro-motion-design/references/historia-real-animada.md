# História real animada: Short de 60–90 s contado em desenho

Formato em que uma **história real, com fatos conferidos**, vira um Short vertical narrado e desenhado em código (SVG na HyperFrames). O que segura os 90 s é a história, não o traço. Texto nosso a partir do guia "Desenho animado com o Claude" (Fabiano, 2026).

**Status: formato em teste.** O primeiro episódio é piloto, e a decisão de virar série vem da retenção dele (`analisar-performance`).

## 1. Quando usar (e quando não)

- **Sim:** caso real de dado, tecnologia, marketing ou negócio que tenha **conflito claro e virada no fim** e caiba em 8–12 cenas. A lição de martech é o comentário final, nunca o enredo.
- **Não:** história recontada de vídeo de outro canal (volte à fonte primária e conte com ângulo próprio; o YouTube pode recusar monetização a conteúdo reaproveitado), lenda sem fonte, história com versões que brigam e não dá para marcar, tragédia com vítima identificável tratada como entretenimento, pessoa privada.
- O traço segue a marca: mascotes e spec visual de vídeo da sua marca, dialetos de `estilos-de-referencia.md`. Não imitar o visual de desenho de TV, canal ou estúdio existente.

## 2. Os tipos de história e o gancho de cada um

| Tipo | O que segura | Molde de gancho (1ª frase, ≤ 2 s) |
| --- | --- | --- |
| **Erro caro** | detalhe bobo com consequência gigante | "[Quem] perdeu [o quê, em número] porque [detalhe absurdo]." |
| **Golpe ou plano absurdo** | o plano que não devia dar certo e deu | "[Quem] fez [coisa impossível], e voltou para fazer de novo." |
| **Virada de dinheiro** | uma decisão que fez ou desfez uma fortuna | "[Situação comum], e [prazo] depois [resultado em número]." |
| **Herói comum** | pessoa qualquer que decide em segundos | começa no instante da decisão, não na biografia |
| **Resgate ou contagem regressiva** | prazo com algo em jogo | o número do prazo na primeira frase |
| **Da marca** (cliente, quem fundou, origem) | a pessoa como herói; a marca aparece uma vez, no último quarto | "[Quem] chegou com [problema em número] e em [prazo] estava [resultado em número]." — só números que a marca autorizou e que podem ser ditos em público |

Contradição ou pergunta que só o vídeo responde funciona no título; título bom não salva história fraca.

**Pautas para pesquisar** (nenhum fato aqui é fonte; cada uma passa pela §3 antes de existir): sonda que se perdeu por unidade de medida misturada entre equipes (erro caro de dado); contador de visualizações que estourou o limite do número inteiro (erro caro de engenharia); deploy que fez uma corretora perder fortuna em minutos (erro caro de operação); troca de fórmula de refrigerante que o público rejeitou (erro caro de pesquisa); previsão de gravidez por dados de compra (bom exemplo de história **contestada**: só entra marcando o que é versão).

## 3. Etapa 0: a história com fonte (antes de qualquer roteiro)

1. Proponha 5 histórias do tipo pedido, uma linha cada, com o motivo de prender.
2. Na escolhida: linha do tempo com data, lugar, nomes e números, **cada fato com link da fonte** (preferir fonte primária: relatório oficial, processo, veículo de origem). Nenhum fato, número ou citação sem fonte verificada.
3. Marque o que é **contestado**, o que tem versões e o que é lenda. Contestado só entra dito como versão.
4. Feche com um resumo de ~150 palavras: é a única entrada da etapa 1.
5. Nada de fala inventada de pessoa real. Sem fonte, diga que não achou.

Portão: **≥ 3 fatos com fonte** e nenhum número sem origem.

## 4. Etapa 1: o plano (só texto, depois do OK é que se desenha)

Saída na **tabela de 3 colunas** desta skill (o validador exige), expandida para a tabela de cenas da skill `producao-de-video` na passagem à produção. O plano traz:

1. **Fatos usados**, cada um com a fonte; o que não estiver no resumo vem marcado como sugestão.
2. **Gancho:** 3 opções com conflito, contradição ou número, e a escolhida.
3. **Arco:** abre no absurdo → situa com ano, lugar e hora → o problema cresce → virada no fim.
4. **8–12 cenas**, cada uma com início e fim em segundos, narração exata, o que aparece e o movimento de câmera. Narração a ~2,5 palavras/s: **150–225 palavras para 60–90 s**.
5. **Ficha do elenco:** nome, silhueta, 3–5 cores em hex, traço marcante presente em toda cena, expressões necessárias (construção em código: referência de direção por termo e número da skill `producao-de-video`).
6. **Cenários:** 3–5, cada um com 3 camadas (fundo, meio, frente) para o parallax.
7. **Final:** fecha a história numa frase, dá o comentário de martech em uma linha e termina numa imagem que conversa com a primeira, para o Short emendar no loop.

Portão: quem responde pelo vídeo aprova o plano. Mudança de história e de ritmo se faz aqui, onde custa uma mensagem.

## 4.1 Biblioteca do estilo (uma vez, antes do 1º episódio)

Prática tirada de um tutorial de canais desse formato (youtube.com/watch?v=tmgwfcIcD0w, 2026-12-04). Só o método entrou aqui; a ferramenta do vídeo não entrou.

- **Ensine o conceito, não "copie o estilo".** Pedir "faça igual" devolve a média, o clichê. Descreva o que faz o estilo funcionar: a regra de camadas (aqui, personagem 2D com contorno sobre cenário com profundidade, as 3 camadas do item 6 da §4), o traço, a câmera e o ritmo.
- **Referência analisada quadro a quadro no trecho de movimento.** O mosaico a 1 quadro/s (análise de referência da skill `producao-de-video`) serve para paleta, composição e estrutura e perde zoom, profundidade e expressão. Para o movimento, meça um trecho curto no fps nativo pela skill `reanimate` (passo "Meça"), com o arquivo que você tem direito de usar.
- **Separe tudo numa biblioteca do projeto, com prancha visual:** elenco, expressões de cada personagem, cenários por camada, movimentos (com a curva pelo pico de velocidade da skill `producao-de-video`), câmera, paleta e texturas. Todo episódio **lê da biblioteca** e não redesenha do zero: fica coerente e gasta menos.
- **Volte sempre à raiz validada.** O episódio novo parte da biblioteca e do piloto aprovado, nunca do episódio anterior, porque cópia de cópia deriva a cada geração. Achou uma referência nova? Atualize a biblioteca, com data, e não o episódio.
- **Rodada de refino com lista fixa** antes da crítica: movimento, expressão, câmera, cor e textura, cada um conferido contra a biblioteca.
- **Hipótese a medir, não regra:** o tutorial pede troca de plano a cada 1–1,5 s nesse gênero e atribui a regra ao MrBeast, sem fonte. Aqui a cena narrativa continua com a duração do item 4 da §4, e a câmera nunca fica parada mais de 2 s. Teste planos de 1–1,5 s dentro da cena num episódio piloto e decida pela retenção (`analisar-performance`).

## 5. Etapa 2: produção (pela `producao-de-video`, não por gravação de tela)

O guia de origem grava a tela de um HTML; aqui o render é quadro a quadro na HyperFrames, sem engasgo, e passa pelos portões da `producao-de-video` (amostra, verificador, folha, crítica com nota). O que o formato acrescenta:

- **Relógio único:** cada quadro desenhado a partir do tempo `t`, sem depender do quadro anterior; nada de `Math.random` sem semente.
- **Câmera viva:** nenhum trecho parado por mais de 2 s; zoom curto (1,00 → 1,08 em ~0,3 s) em número e palavra forte; corte seco ou empurrão de câmera na troca de cena.
- **Personagem vivo:** piscada a cada 3–4 s, respiração, boca que mexe quando a narração fala dele; nenhum muda de cor, proporção ou roupa entre cenas.
- **Ano, valor e idade** entram como etiqueta grande na cena em que aparecem, com a fonte na descrição.
- **Legenda** em blocos de 1–3 palavras, palavra-chave em destaque, entre ~55% e 72% da altura do palco e longe das laterais (área segura do Short: `ritmo-e-tempo.md`). Nunca sobre o rosto de um personagem.
- **Capa** desenhada no próprio projeto: personagem principal em close na expressão mais forte, 2–4 palavras grandes no terço de cima.
- **Narração:** voz padrão do projeto ou a de quem apresenta; o vídeo precisa se entender também no mudo, pela legenda.

## 6. Publicação

Acima de 59 s, a trilha tem de ser própria ou da Biblioteca de áudio do YouTube Studio; miniatura, declaração de IA (desenho irrealista: não precisa) e risco de série repetitiva: referência de publicação no YouTube Shorts da skill `producao-de-video`.

Texto do envio, tirado do roteiro e sem fato novo: 5 títulos de até 60 caracteres com contradição ou pergunta (lint em `yt-package`), descrição de 3 linhas (fato principal, ano, lugar) mais uma linha com as fontes, e um comentário fixado que puxa conversa sem pedir like.

## 7. Erros que o formato provoca

| Sintoma | Causa | Reparo |
| --- | --- | --- |
| personagem muda de cara entre cenas | cada cena desenhou do seu jeito | constantes no topo e uma função por personagem |
| parece slide | câmera parada, troca de cena com tela estática | câmera contínua, ação secundária no elenco |
| legenda some sob a interface | caiu na faixa de baixo | prender a faixa vertical da legenda |
| Short bloqueado depois de publicado | > 1 min com trilha reivindicada | trilha própria ou da Biblioteca do Studio, ou cortar para 59 s |
| história contestada dita como fato | etapa 0 pulada | voltar à §3 e marcar a versão |
