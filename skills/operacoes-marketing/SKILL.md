---
name: operacoes-marketing
description: >-
  Operações de marketing: SOP e runbook que são seguidos (dono é papel, passo com resultado
  observável, "quando dá errado"), definições que travam a operação (lead, MQL, churn), funil
  vs jornada, priorizar com RICE/ICE, e a cadência que acompanha decisões (planejado ×
  realizado, problema que volta vira análise de causa). Use para "escreve o SOP", "documenta
  esse processo", "como priorizar", "o que é MQL aqui", "como eu acompanho isso", "o mesmo
  problema toda semana". NÃO use para sistema de documentação (`documentation-strategy`),
  roteamento de lead (`revops`), automatizar (`automacoes-integracoes`), métricas
  (`dados-e-metricas`) nem relatório do período (`relatorio-recorrente`).
---

# Operações de marketing — o processo antes da ferramenta

Processo não documentado é memória de uma pessoa. A saída certa aqui é quase sempre **um artefato** — SOP, mapa de funil, definição escrita, backlog priorizado —, não um conselho.

## Anatomia de um SOP que é seguido

```markdown
# SOP — <tarefa, verbo no infinitivo>
**Dono:** <papel> · **Frequência:** · **Última revisão:** · **Tempo médio:**
**Entrada:** <o que precisa existir para começar e de quem vem> · **Saída:** <o que existe ao terminar e onde fica>
## Quando roda            <gatilho concreto>
## Pré-requisitos         <acessos, arquivos, aprovações, com caminho>
## Passos                 1. <ação no imperativo> → <resultado observável>
## Como saber que deu certo
## Quando dá errado       | Sintoma | Causa provável | O que fazer |
## O que NÃO fazer        <os erros já cometidos — a parte mais valiosa>
```

Quatro regras: **dono é papel, não pessoa** · **entrada e saída verificáveis, com dono de cada uma** · **todo passo tem resultado observável** ("conferir que o UTM bate com a planilha", não "revisar a campanha") · **"quando dá errado" é obrigatória** — é por ela que alguém volta ao documento. Documento que virou regra permanente para o assistente vira **skill**, não SOP.

## Definições que precisam estar escritas

| Termo | A pergunta que a definição responde |
| --- | --- |
| Lead | o que exatamente conta? |
| MQL | qual comportamento marca a passagem? quem declara? |
| Oportunidade | quem aceita ou rejeita, em quanto tempo, com base em quê? |
| Ativo / churn | a partir de quanto tempo sem uso deixa de ser cliente? |

Sem sistema que as sustente, marque como definições de intenção e ligue cada uma ao evento que precisaria existir para medi-la.

## Funil × jornada

**Funil** é a visão da empresa (etapas, volume, taxa de passagem — serve para achar onde vaza). **Jornada** é a visão da pessoa (o que tenta resolver, onde busca, o que a atrapalha — serve para achar o que criar). Documente os dois com o mesmo evento de referência. Gabarito de funil: etapa · definição observável · evento que a mede · volume · passagem · vazamento suspeito.

## Priorizar — e dizer não

RICE quando há estimativa de alcance; ICE quando não. O valor está em forçar a conversa sobre alcance e confiança, não no número. **Confiança é a coluna que importa** — impacto alto com confiança baixa é experimento, não entrega. Esforço estimado por quem executa. Dependência, prazo externo e risco entram como veto. Backlog sem linha visível de "não vamos fazer" é lista de desejos. Priorizar entre problemas ainda não é escolher a restrição — isso vem antes, na skill `triagem-de-restricao`.

## Rotina operacional mínima

Semanal: o que publicou e performou, pauta, fila de conteúdo. Mensal: auditoria de busca e comparação com o mês anterior; conferência de dado entre fontes. Trimestral: stack, acessos, o que está pago sem uso. Automação recorrente só para leitura e preparo.

## Acompanhar o que foi decidido

Rotina sem dono e prazo vira relato. A cadência em três camadas (semanal, mensal, trimestral), a pauta que termina em decisão, o planejado × realizado e a **regra da reincidência** (problema que aparece pela terceira vez sai da pauta e vira análise de causa) estão em [`references/cadencia-e-reincidencia.md`](references/cadencia-e-reincidencia.md). Comece com uma revisão semanal de 30 minutos.

## Referências

| Se a pergunta é… | Abra |
| --- | --- |
| cadência, pauta, planejado × realizado e regra da reincidência | [`references/cadencia-e-reincidencia.md`](references/cadencia-e-reincidencia.md) |


## Guard-rails

Documentar, mapear e priorizar: livre. Alterar processo que outras pessoas seguem, mudar definição em sistema, publicar SOP como oficial: peça confirmação — documento errado seguido com confiança é pior que inexistente.
