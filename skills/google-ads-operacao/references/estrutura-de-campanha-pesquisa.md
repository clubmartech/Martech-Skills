# Estrutura de campanha — Rede de Pesquisa

Do negócio à campanha pronta para importar: palavras de fundo de funil, negativas em duas camadas, agrupamento, três RSAs por grupo e o CSV do Ads Editor.

---

## 1. Só fundo de funil

A pergunta que filtra tudo: **"como alguém prestes a comprar abriria o Google agora?"**

**Entra:** serviço + cidade/bairro · serviço + intenção ("empresa de", "orçamento", "contratar", "preço", "quanto custa") · serviço + urgência ("24 horas", "hoje", "urgente") · serviço + qualificador de decisão ("com garantia", "registrado", "com laudo", "perto de mim") · marca própria, quando o site já tem tráfego de marca.

**Não entra — vira negativa:** "o que é", "como fazer", "caseiro", "receita", "sozinho", "grátis", "download", "PDF" · pesquisa acadêmica, curso, apostila, concurso · emprego, vaga, salário · termo institucional de concorrente (só com decisão explícita do usuário, e nunca em nicho onde isso gera reprovação).

**Regra prática: 10 a 25 palavras no projeto inteiro.** Menos não cobre a demanda; mais é volume que nenhuma conta nova consegue avaliar.

## 2. Classificação de intenção

| Rótulo | Significado | Exemplo |
| --- | --- | --- |
| `excl` | intenção exclusiva de compra | "empresa de dedetização em curitiba" |
| `70` | provável compra, com parte informacional | "preço dedetização apartamento" |
| `50` | ambígua — só com negativas fortes e lance menor | "dedetização de baratas" |

Termos `50` são os que mais queimam orçamento.

## 3. Correspondências

- **Exata + Frase** é o padrão de toda palavra que entra.
- **Ampla** só em cauda longa muito específica **e** em conta com conversão configurada. Em conta nova, ampla é o caminho mais rápido para gastar sem aprender nada.
- Escreva em minúsculas, sem colchete e sem aspas — o tipo vai na coluna própria do CSV; colchete no texto duplica o critério na importação.
- Limites do Google: 80 caracteres e 10 palavras por palavra-chave.

## 4. Estimativa de volume e CPC, quando não há Planejador

São **estimativas fundamentadas** e precisam aparecer rotuladas como tal em todo lugar. Havendo ferramenta de dado real no ambiente (Planejador, Semrush, CSVs de palavras-chave que você já exportou), use-a e troque o rótulo para dado real.

**Volume mensal — ancoragem por porte de praça**, partindo do termo principal ("head"):

| Praça | Head de serviço local | Com modificador | Cauda longa |
| --- | --- | --- | --- |
| Capital / região metropolitana (>1 mi) | 500 – 2.000 | 20–40% do head | 5–15% |
| Cidade média (200 mil – 1 mi) | 100 – 500 | 20–40% | 5–15% |
| Cidade pequena (<200 mil) | 10 – 100 | 20–40% | quase sempre "sem volume" |
| Nacional / e-commerce / digital | 2.000 – 20.000 | 10–30% | 2–10% |

Ajustes: sazonal fora de temporada, corte pela metade · nicho de urgência (chaveiro, guincho, desentupidora), aumente o head em até 50% · serviço de nome técnico pouco usado pelo público, reduza. Arredonde em múltiplos de 10 abaixo de 200 e de 50 acima. Sem base para estimar, use zero e escreva "sem volume" — **precisão decimal em estimativa é mentira com aparência de dado**.

**CPC — faixa típica no Brasil:**

| Nicho | Faixa |
| --- | --- |
| Serviço local (reforma, limpeza, pragas, chaveiro) | R$ 2 – 10 |
| Saúde e estética | R$ 4 – 15 |
| Jurídico | R$ 8 – 30 |
| Financeiro, crédito, seguros | R$ 8 – 35 |
| **Educação e cursos** | **R$ 3 – 12** |
| B2B / software / indústria | R$ 8 – 40 |
| E-commerce de ticket baixo | R$ 0,80 – 4 |
| Imóveis e alto ticket | R$ 5 – 25 |

Posicione dentro da faixa pelo que a pesquisa mostrou: muito concorrente anunciando empurra para o teto; nicho pouco disputado ou praça pequena, para o piso. Termo `excl` custa mais que `50` do mesmo grupo.

**Coerência obrigatória:** com o orçamento diário e o CPC estimado, quantos cliques por dia a campanha compra? Menos de 3 cliques/dia é orçamento apertado para o nicho — avise e diga qual valor daria uma leitura mínima. **Não mude o orçamento do usuário sem falar.**

## 5. Negativas — duas camadas

**Camada 1, na campanha** (vale para todos os grupos). Lista universal de partida:

```
grátis · gratuito · como fazer · o que é · significado · caseiro · receita · sozinho
curso · aula · apostila · pdf · download · planilha modelo · trabalho escolar
emprego · vaga · salário · quanto ganha · concurso · estágio
reclamação · reclame aqui · processo · é confiável
```

**Remova da lista o que faz parte do negócio** — uma escola precisa de "curso"; uma consultoria de RH precisa de "vaga". Manter negativa que mata o próprio serviço é o erro mais caro desta etapa.

**Camada 2, no grupo:** recorta o que confunde aquele tema — serviço parecido que não se faz, público errado, região não atendida, faixa de preço de outro produto. **Cada grupo precisa de pelo menos uma negativa própria.** Tipo padrão `Frase`; use `Exata` quando a palavra sozinha tem uso legítimo em outra combinação.

## 6. Agrupamento

- **1 solução = 1 campanha.** Público, ticket e objeção diferentes nunca dividem campanha.
- **1 tema = 1 grupo**, com 3 a 8 palavras que poderiam ser respondidas pelo mesmo anúncio. *Se você não conseguiria escrever um título que serve para todas as palavras do grupo, o grupo está errado.*
- Cada grupo tem: nome curto, racional em uma frase, URL final da página mais específica que existir, e paths de até 15 caracteres.
- Urgência, preço e comparação merecem grupos separados — a intenção muda o anúncio inteiro.
- Teto do projeto: **4 campanhas, 8 grupos.** Estrutura enxuta aprende mais rápido.

## 7. Três RSAs por grupo

Três **ângulos de verdade diferentes**, não três variações da mesma ideia:

| Anúncio | Ângulo | Quem ele ataca |
| --- | --- | --- |
| A — Serviço | a solução direta: o que é, escopo, entrega | quem já decidiu contratar e compara fornecedores |
| B — Condição | preço, prazo, facilidade, garantia, forma de contratar | quem trava no custo e no risco |
| C — Dor | a dor, a urgência e a objeção principal | quem ainda está adiando |

Adapte: grupo de urgência troca o C por prontidão; grupo de comparação troca o B por prova (registro, laudo, tempo de mercado); nicho regulado troca promessa por informação.

**Títulos:** 8 a 12 por anúncio (o Google aceita 15; menos de 6 derruba o desempenho) · **máximo rígido de 30 caracteres** · **T1 contém a palavra-chave principal do grupo** · T2 e T3 trazem benefício e diferencial, sem repetir palavra relevante do T1 · distribua os temas (o que é · onde é · diferencial · prova · condição · chamada para ação), porque o Google combina três por vez · abrevie para caber sem virar sopa de letras (`c/`, `p/`, `24h`, `m²`) · nada de CAPS LOCK, pontuação decorativa ou "!!!".

**Descrições:** 3 a 4 por anúncio (mínimo 2) · **máximo rígido de 90 caracteres** · aprofundam o que o título abriu, nunca o repetem · cada uma termina em algo concreto (o que está incluso, como contratar, qual a garantia).

**Paths:** `path1` e `path2`, até 15 caracteres, sem acento e sem espaço — reforçam o tema na URL visível.

**Os 7 critérios de força do anúncio:** (1) T1 com a palavra principal · (2) ao menos 6 títulos · (3) todos os títulos ≤30 · (4) todas as descrições ≤90 · (5) ao menos 2 descrições · (6) sem repetição entre os três primeiros títulos · (7) aproveitamento médio dos títulos acima de 18 caracteres. Mire 7/7.

**O que reprova o anúncio:** promessa absoluta ou garantia de resultado ("cura", "100% de aprovação", "lucro garantido", "sem risco") · superlativo sem prova ("o melhor do Brasil", "nº 1") sem fonte pública verificável.

## 8. Exportação

A entrega é um **CSV no layout do Google Ads Editor** (campanha, grupo, palavra, tipo de correspondência, negativa, títulos, descrições, paths, URL final) mais, quando fizer sentido, o layout de upload em massa. Conferir antes de entregar: nenhum título acima de 30, nenhuma descrição acima de 90, nenhuma palavra com colchete no texto, toda URL final apontando para página que existe.

**Importar é ação do usuário.** A skill entrega o arquivo e a recomendação — nunca altera conta em produção.

### 8.1 Depois de importar no Editor: desligar o que o CSV não decidiu

Desde o Google Ads Editor 2.14 (notas de versão citam só "2026 release"; cobertura de 12/11/2026), **campanha de Pesquisa nova nasce com AI Max, text asset automation e Final URL expansion ligados por padrão** ([notas da versão](https://support.google.com/google-ads/editor/answer/18835571) · [notícia no Club Martech](https://clubmartech.com.br/noticias/google-ads-editor-2-14-ai-max-padrao/)). Os três contradizem a premissa desta estrutura: a palavra-chave define o público, os títulos são os do CSV e cada grupo aponta para a URL mais específica.

Por isso, na entrega do CSV, inclua o passo de conferência para o usuário fazer **antes de postar as alterações**:

1. Abrir as configurações de cada campanha nova no rascunho do Editor e conferir AI Max, geração automática de textos e expansão de URL final.
2. Desligar os três, salvo decisão explícita de manter (site com conteúdo confiável, meta clara, conta com conversão de venda configurada). Página de destino exata — oferta regulada, preço sensível, LP com checkout — pede expansão desligada.
3. Se a expansão ficar ligada, cadastrar as exclusões de URL (páginas que não podem receber tráfego pago).
4. Alinhar a versão do Editor na equipe e comparar campanhas criadas antes e depois da atualização.

As notas não dizem se o padrão vale para importação por planilha, interface web ou API, nem se afeta campanha existente: confira o estado real na conta em vez de supor. Nas campanhas já no ar, nada se altera daqui — a recomendação vai para o usuário.
