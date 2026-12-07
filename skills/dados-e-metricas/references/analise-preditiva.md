# Previsão e análise preditiva

Referência da skill `dados-e-metricas`. Abra quando o pedido for previsão, projeção, tendência, sazonalidade, "quanto vamos ter em dezembro", "isso é crescimento ou ruído".

Escrito à mão porque as skills públicas de previsão pressupõem time de dados e histórico transacional. O caso comum em escola, blog e infoproduto é ter só série de tráfego — e isso muda o que é honesto prometer.

## A pergunta que evita 90% do erro

**Previsão para decidir o quê?** Projeção que não muda decisão é exercício. As três que costumam valer:

| Pergunta real | O que se precisa |
| --- | --- |
| "Se eu não fizer nada, onde chego?" | linha de base — a mais útil e a mais ignorada |
| "Esse mês foi bom ou foi sorte?" | comparação com a variação normal da série |
| "Quanto conteúdo/tráfego preciso para X matrículas?" | ⚠️ **não é respondível sem a taxa de conversão medida** — confira no seu documento de metas e métricas se ela existe |

## O que o seu dado sustenta — exemplo de avaliação

| Nível | Sustenta? | Por quê |
| --- | --- | --- |
| **Descritivo** — o que aconteceu | ✅ | ex.: Search Console com mais de 12 meses, views diárias de métricas e aquisição |
| **Diagnóstico** — por que aconteceu | ✅ com ressalva | segmentação existe; causa quase nunca é separável |
| **Previsão de tendência** — para onde vai | ⚠️ com faixa, nunca com número único | série tem histórico, mas depende de fatores externos (algoritmo de busca) |
| **Previsão de conversão** — quantas matrículas | ❌ se não há evento de conversão instrumentado | sem o evento, não há taxa para projetar |
| **Modelagem causal / MMM** | ❌ se não há investimento em mídia com variação suficiente | o modelo não tem o que separar |

Dizer isso é parte da entrega. Projeção de matrícula a partir de tráfego, sem taxa de conversão medida, seria número inventado com aparência de análise.

## Método enxuto que funciona com esta série

Não monte modelo. Três passos resolvem quase tudo:

1. **Decomponha a série** em nível, tendência e sazonalidade. Olhe 12+ meses — 3 meses não mostram sazonalidade e é o erro mais comum.
2. **Meça a variação normal.** Calcule a variação mês a mês do histórico. Se o mês atual está dentro dela, **não é sinal** — é a série sendo ela mesma.
3. **Projete em faixa**, com o pior e o melhor caso plausíveis a partir dessa variação. Um número único é falsa precisão.

```sql
-- linha de base + variação mês a mês, a partir do que já existe
SELECT
  FORMAT_DATE('%Y-%m', data)                        AS mes,
  SUM(sessoes)                                      AS sessoes,
  SUM(sessoes) - LAG(SUM(sessoes)) OVER (ORDER BY FORMAT_DATE('%Y-%m', data)) AS delta,
  SAFE_DIVIDE(SUM(sessoes) - LAG(SUM(sessoes)) OVER (ORDER BY FORMAT_DATE('%Y-%m', data)),
              LAG(SUM(sessoes)) OVER (ORDER BY FORMAT_DATE('%Y-%m', data))) AS variacao
FROM `seu_projeto.seu_dataset.vw_metricas_diarias`
WHERE data >= DATE_SUB(CURRENT_DATE(), INTERVAL 18 MONTH)
GROUP BY mes ORDER BY mes;
```

Ajuste nomes de projeto, dataset e coluna ao schema real — confira a definição da view no seu repositório antes de rodar.

## As quatro armadilhas

| Armadilha | Como aparece | Antídoto |
| --- | --- | --- |
| **Regressão à média** | um mês excepcional é lido como novo patamar | compare com a variação normal antes de comemorar |
| **Mês parcial** | setembro no dia 6 parece queda de 80% | nunca compare mês incompleto; anote o corte |
| **Extrapolar linha reta** | "crescendo 10%/mês, em um ano é 3×" | tráfego orgânico satura. Diga o teto plausível |
| **Confundir correlação com causa** | duas mudanças no mesmo mês | relate as duas e diga que o dado não separa. Ver `pensamento-critico` |

Exemplo típico: expansão de verbetes e correção de meta description aconteceram na **mesma janela** que a variação de impressões. Não são separáveis pelo dado disponível. Conclusão honesta: "as duas juntas".

## Para medir causa, não é previsão — é experimento

Quando a pergunta é "isso funcionou?", nenhuma projeção responde. Aí é `incrementality-testing` (geo holdout, ghost ads) ou `ab-testing`. Previsão descreve; experimento atribui.

## Formato da entrega

```markdown
**Pergunta:** <a decisão que a previsão serve>
**Faixa projetada:** <mín> a <máx> em <janela> — com <n> meses de histórico

**Base:** série, janela, o que foi excluído
**Premissas:** o que precisa continuar verdadeiro para a faixa valer
**O que não sustenta:** o que foi pedido e o dado não permite
**O que mudaria a projeção:** o evento que invalida
```

O bloco "o que não sustenta" é obrigatório. Previsão entregue sem ele é lida como certeza.
