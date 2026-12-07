# n8n, Make, Zapier ou script — qual escolher

Referência da skill `automacoes-integracoes`. Abra quando a pergunta for "qual ferramenta de automação", "vale migrar de X para Y", "isso é caso de n8n?".

Escrito à mão porque **nenhuma skill pública compara iPaaS de forma útil** — o que existe é material de fornecedor.

## A pergunta que vem antes

**Isto precisa de automação?** Três vezes por mês à mão custa menos que manter um fluxo. A lista completa de "não automatize" está na skill; o resumo: publicação em nome da marca, volume baixo, regra que ainda muda, ninguém para monitorar, erro caro e irreversível.

## Matriz de decisão

| Situação | Escolha | Por quê |
| --- | --- | --- |
| Lógica com vários passos, condição, retry, custo previsível | **n8n** | tem um acervo público grande de templates, e o custo não escala por operação |
| Dado sensível que não deve passar por SaaS de terceiro | **n8n self-host** | o dado fica na sua infra |
| Conector pronto para um SaaS que o n8n não tem | **Make** | catálogo grande, editor visual bom para fluxo ramificado |
| Integração simples e pontual entre dois SaaS populares | **Zapier** | o mais rápido de montar; o mais caro por volume |
| Transformação de dado em lote, repetível, versionável | **script Python** + agendamento | não é caso de iPaaS. Vai para o Git, tem diff e teste |
| Conteúdo no WordPress | **MCP próprio ou wp-cli** | ver `site-wordpress` |
| Consulta e agregação de dado | **view / scheduled query no BigQuery** | ver `dados-e-metricas` |

## Os critérios que decidem de verdade

| Critério | n8n | Make | Zapier | Script |
| --- | --- | --- | --- | --- |
| Custo por volume | baixo (fixo se self-host) | médio, por operação | **alto**, por tarefa | ~zero |
| Curva de aprendizado | média | baixa | **baixa** | alta |
| Self-host possível | **sim** | não | não | n/a |
| Lógica complexa, loop, erro tratado | **boa** | boa | limitada | total |
| Catálogo de conector | bom | **muito bom** | **muito bom** | manual |
| Versionável em Git | JSON exportável | limitado | limitado | **nativo** |
| Acervo público de templates | **grande** | médio | médio | — |

**Se você já opera n8n self-hosted, faça dele o padrão** — pelo acervo e pelo custo. Make ou Zapier entram como exceção justificada por conector que falta, não por preferência.

## Custo — a conta que surpreende

Zapier e Make cobram por **operação executada**, não por fluxo. Um fluxo que roda a cada 5 minutos executa ~8.640 vezes por mês. O mesmo fluxo a cada 4 horas executa 180.

Antes de escolher, calcule: `execuções/mês × operações por execução`. E comece com **a menor frequência que resolve** — quase nunca é 5 minutos.

## Quando migrar (e quando não)

Migrar automação que funciona é dos trabalhos com pior retorno. Vale só se:

- O custo por volume já dói e o volume vai crescer.
- O fluxo precisa de lógica que a ferramenta atual não faz, e o contorno já quebrou.
- O dado não deveria estar passando por terceiro.

**Não migre** porque a outra ferramenta é mais bonita, porque o acervo é de n8n, ou porque "seria mais organizado". Fluxo em produção que roda é ativo; migração é risco sem receita.

## Armadilhas comuns às três

| Armadilha | O que fazer |
| --- | --- |
| Credencial dentro do fluxo exportado | JSON de terceiro às vezes traz `id` ou token. Confira antes de importar; nunca comite segredo de volta no repositório |
| Nó de comunidade ou biblioteca não oficial | pode não existir na sua instância, e no caso de WhatsApp viola os termos da Meta |
| Falha silenciosa | automação sem alerta falha e ninguém sabe. Alerta para uma pessoa, sempre |
| Sem forma de desligar | a linha mais importante do documento do fluxo é **como desligar** |
| Fluxo sem dono | morre em três meses. Dono é papel, não pessoa |

## Antes de ativar — pergunte

Ativar workflow, criar webhook público, conectar credencial de produção ou rodar lote que escreve em sistema externo são gatilhos de pergunta: peça o aval de quem responde pelo sistema antes.

Importar workflow **desativado**, ler, desenhar e testar com dado fake: livre.

E leia os nós antes de ativar template de terceiro — workflow é código executável, e pode fazer chamada externa que você não pediu.
