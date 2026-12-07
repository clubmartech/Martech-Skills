# Formato do relatório de pesquisa de mercado

Modo completo. Para o modo rápido, use os 5 blocos listados no `SKILL.md` e pare.

Regra que vale para o documento inteiro: **toda célula com número tem fonte e ano**. Célula sem fonte sai com `[sem fonte]` — visível, não apagada.

---

```markdown
# Pesquisa de mercado — <tema>

**Decisão que esta pesquisa informa:** <a decisão, com prazo>
**Recorte:** <geografia · segmento · período>
**Data da pesquisa:** <AAAA-MM-DD>
**Confiança geral:** alta / média / baixa — <por quê, em uma linha>

## Resumo executivo
<3 a 5 frases: o achado principal, a maior oportunidade, o maior risco. Escreva por último.>

## 1. Mercado

| Métrica | Valor | Recorte | Ano | Fonte | Medido ou projetado |
|---|---|---|---|---|---|
| TAM | | Brasil | | | |
| SAM | | | | | |
| Crescimento | | | | | |

**Como o SAM foi calculado:** <a conta, passo a passo, com a premissa à vista>

**Contexto do setor:** <2 a 3 parágrafos: o que mudou, o que está mudando, o que é sazonal ou regulatório>

**Onde as fontes divergem:** <preserve o conflito, não escolha o número conveniente>

## 2. Público

**Segmento principal**
- Quem é: <demografia — com fonte, não com suposição>
- O que quer resolver: <dor, desejo, contexto de decisão>
- O que trava a compra: <objeção, preço, tempo, confiança>
- Onde decide: <canal, momento, quem influencia>
- Evidência: <pesquisa, busca, entrevista — com a fonte>

**Segmentos secundários:** <os que têm potencial, com o que falta saber sobre cada um>

**O que o público NÃO é:** <quem foi descartado de propósito, e por quê>

## 3. Concorrência

| Concorrente | Posição | Preço/ticket | Forças | Fraquezas | Movimento recente | Fonte |
|---|---|---|---|---|---|---|

Inclua sempre: a **alternativa gratuita**, o **fazer na mão** e o **não fazer nada**.

**Leitura da concorrência:** <como o setor se diferencia hoje, e qual promessa já está desgastada>

## 4. Oportunidades

| # | Oportunidade | Tamanho | Concorrência | Viabilidade para nós | Prioridade |
|---|---|---|---|---|---|

Para cada uma: **por que ela existe** (a lacuna concreta) e **o que precisaria ser verdade** para valer a pena.

**Foco recomendado:** <uma, com a justificativa e o que se está deixando de fazer ao escolhê-la>

## 5. Riscos

| Risco | Categoria | Impacto | Probabilidade | Como verificar antes | Mitigação |
|---|---|---|---|---|---|

Categorias: regulatório · tecnológico · mercado · competitivo · econômico · dependência de plataforma.

## 6. O que esta pesquisa NÃO responde
<As lacunas, e o que custaria descobrir cada uma.>

## 7. Próximos passos
- [ ] <verificação executável em uma semana>
- [ ] <…>

## Fontes
| # | Fonte | Ano | O que sustenta | Link |
```

---

## Erros comuns ao preencher

**TAM global usado como TAM brasileiro.** É o erro mais frequente. Número em dólar, de relatório internacional, colado como se descrevesse o Brasil.

**SAM sem conta à vista.** SAM é uma derivação — quem não mostra a conta não permite discordar de um passo, só do total.

**Concorrente listado sem preço.** Sem ticket, a matriz não informa posicionamento nenhum.

**Oportunidade que é só "o concorrente não tem".** Ausência de funcionalidade não é demanda. Precisa de sinal de que alguém quer e paga.

**Risco sem verificação.** Risco que não vira uma checagem concreta é preocupação, e preocupação não entra em decisão — ver a skill `simulacao-de-consequencia`.

**Seção de lacuna vazia.** Toda pesquisa tem lacuna. Vazia significa que ninguém procurou.
