# Estado da fonte e etiquetas de evidência

Texto único de verdade para quem pesquisa em rodadas (notícias do dia, levantamento de mercado, síntese de material): o que cada fonte devolveu e quanto cada fato aguenta. Outras skills e agentes apontam para cá em vez de repetir.

O erro que isto evita: confundir **"não achei"** com **"não consegui olhar"**. Feed que respondeu 403, página que pediu login ou busca cortada por limite de taxa não provam ausência; escrever "nada encontrado" nesses casos transforma falha de acesso em conclusão.

## Estado por fonte, em cada rodada

Toda fonte consultada termina a rodada com um estado:

| Estado | Quando | O que se pode escrever |
| --- | --- | --- |
| `ok` | respondeu e trouxe achados | os achados, com fonte |
| `vazio` | respondeu por inteiro e não há achados no recorte pedido | "nada encontrado em X, no período Y" — **só aqui** |
| `parcial` | respondeu incompleto: paginação não percorrida, limite de resultados, texto cortado, só parte do período | os achados, mais o recorte que não foi coberto |
| `falhou` | 403, timeout, login, limite de taxa, página mudou de estrutura, arquivo ilegível | o impedimento; nunca "nada encontrado" |

**Regra:** nunca escrever "nada encontrado" quando a fonte falhou (nem quando respondeu `parcial`: aí vale "nada encontrado no trecho coberto"). Para `falhou` e `parcial`, registre:

1. **Impedimento:** o sintoma literal (código, mensagem, onde cortou).
2. **O que foi tentado:** alternativa legítima usada (busca web, outro veículo, versão em cache oficial) e o que ela devolveu. Não contorne login, bloqueio nem limite de taxa; o que fazer em cada tipo de erro está em a referência de erros de integração da skill `automacoes-integracoes`.
3. **Próxima tentativa:** o que fazer e quando, ou quem precisa destravar (acesso, credencial, autorização).

Na entrega, mostre o estado de cada fonte numa linha ou tabela curta (fonte, estado, impedimento quando houver). Conclusão de ausência ("não há notícia de X hoje", "o material não fala de Y") só vale com **todas** as fontes relevantes em `ok` ou `vazio`; com alguma em `falhou` ou `parcial`, diga "não encontrei nas fontes que responderam: …".

## Trecho não é corpo

O estado `ok` exige que a fonte tenha sido **lida**, e não só encontrada. Estes itens provam que o conteúdo existe, mas não dizem o que ele afirma:

| Você tem | Não é | Para ter o conteúdo |
| --- | --- | --- |
| trecho do resultado de busca, manchete, resumo de agregador ou de IA | o corpo da matéria | abrir a página e ler o texto |
| página sem texto (só a estrutura do app, tela de login, de verificação ou de cookies) | a publicação | outra via legítima de leitura; se não houver, a fonte fica `falhou` |
| número de comentários, primeira dobra de uma discussão | os comentários | carregar e ler os comentários pertinentes |
| lista de legendas disponíveis, título e descrição do vídeo | a fala | baixar a legenda ou transcrever ([como, por plataforma](leitura-por-plataforma.md)) |
| descrição textual de imagem ou vídeo | o que a imagem mostra | ver a mídia; sem isso, não afirme o que ela mostra |

Na entrega, diga qual camada você tem ("li a matéria", "só o resumo da busca", "legenda automática, sem revisão"). Fato apoiado só em trecho leva `evidência fraca` e não sustenta citação literal. Quando a leitura completa exigir um login que a pessoa preferiu não fazer, entregue o que já foi obtido em público e marque a fonte como `parcial`.

## Etiquetas por fato

Duas etiquetas, que podem aparecer juntas:

- **`fonte única`**: só uma fonte **independente** sustenta o fato. Duas matérias que republicam o mesmo comunicado, ou que citam uma à outra, contam como uma.
- **`evidência fraca`**: só fonte secundária, ou sem data, ou número que não dá para verificar na origem (sem método, sem base, sem acesso ao dado).

**Uso:** fato com etiqueta não vira manchete, título nem número destacado sem aviso, no mesmo lugar, do que o enfraquece ("segundo X, único veículo a reportar", "número de fornecedor, sem método publicado"). A etiqueta sai quando a condição deixa de valer: segunda fonte independente, ou abertura da fonte primária.

Fato **sem** etiqueta quer dizer "conferido", não "não avaliado": avalie todo fato antes de deixá-lo sem etiqueta.

## Em registros estruturados

Se a pesquisa guarda fontes e fatos em arquivo estruturado (JSON, planilha), acrescente os campos como **opcionais**, para não quebrar leitor nem validador existente:

- na fonte: `estado` (`ok`, `vazio`, `parcial`, `falhou`) e `impedimento` (texto livre com sintoma, o que foi tentado e próxima tentativa);
- no fato: `etiquetas` (lista com `fonte única` e/ou `evidência fraca`; lista vazia = avaliado, sem etiqueta).

Registro antigo, sem os campos, continua válido: sem `estado`, o estado é "não informado", nunca `ok`; sem `etiquetas`, o fato não foi avaliado quanto a isso e não vira manchete por omissão.
