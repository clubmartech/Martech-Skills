---
name: crm-lifecycle
description: >-
  CRM, segmentação e ciclo de vida: o que decidir antes da ferramenta (entidade, identificador,
  estágios, eventos, base legal, dono), modelo mínimo de contato, RFM e sua versão de engajamento,
  régua a partir de gatilho observável, e o que já existe antes de desenhar. Use para "CRM",
  "segmentação", "base de contatos", "modelo de contato", "RFM", "automação de marketing", "régua
  de relacionamento", "lifecycle", "reativação", "lead frio", "melhores clientes". NÃO use para
  escrever os e-mails (`emails`), pontuação e roteamento de lead (`revops`), cancelamento e
  win-back (`churn-prevention`), prospecção fria (`cold-email`) nem o processo/SLA
  (`operacoes-marketing`).
---

# CRM e ciclo de vida — desenhar antes de comprar

Ferramenta de CRM implantada sobre modelo não decidido produz base suja em três meses. A pergunta útil não é "como configuro" — é **"o que precisa estar decidido antes de existir sistema"**.

## Antes de escolher ferramenta

1. **Entidade central.** Pessoa é quase sempre a resposta — leitor, usuário de ferramenta, lead e cliente são a **mesma pessoa** em momentos diferentes.
2. **Identificador estável.** Sem ele a mesma pessoa entra três vezes.
3. **Estágios e o evento observável** que marca cada passagem.
4. **Eventos a gravar** no contato — cada um precisa existir no analytics ou no formulário, senão a segmentação é intenção sem dado.
5. **Base legal e retenção** de cada campo, antes de coletar.
6. **Quem opera a base toda semana.** Sem dono, vira depósito.

Só então a ferramenta — e "planilha disciplinada + ferramenta de e-mail" precisa ser avaliada explicitamente como opção.

## Modelo de dados mínimo

| Campo | Por quê |
| --- | --- |
| identificador único (e-mail) | identidade |
| nome | personalização |
| origem da primeira visita / do cadastro | atribuição |
| estágio | lead / qualificado / cliente / concluído / inativo |
| consentimento + data + finalidade | sem isto não se envia nada |
| último engajamento | a base de toda segmentação |
| interesses (derivados do consumo) | segmentar por tema, não por demografia |
| origem do dado | qual formulário/ferramenta capturou |

Campo que ninguém usa para decidir mensagem não deveria ser coletado.

## Segmentação que prevê comportamento

Demografia erra o alvo; **o que a pessoa consumiu e quando** acerta. Segmentos típicos: usuário recorrente sem cadastro · leitor recorrente · lead frio (sem engajamento em 60 dias) · interesse declarado por tema · cliente ativo · cliente parado (o momento mais rentável de agir) · concluído.

**RFM** funciona com transação; sem transação recorrente, use recência do último acesso, frequência de consumo e profundidade. **Recência é a variável mais preditiva e a mais barata.** Segmento que não muda comportamento não é segmento, é rótulo — valide com coorte.

## Régua: o gatilho antes da mensagem

| Gatilho | Mensagem faz sentido? |
| --- | --- |
| baixou material X | sim — continuação do tema |
| usou a ferramenta Y duas vezes | sim — o próximo passo |
| abandonou a compra no meio | sim — remoção de dúvida específica |
| 60 dias sem abrir nada | uma vez — depois é remoção |
| "é terça-feira" | não. Cadência sem gatilho é ruído |

**Entregabilidade define se a régua existe.** Confira SPF/DKIM/DMARC do domínio antes de ligar volume; considere subdomínio dedicado para envio em massa.

## Procedimento complementar

Quando precisar transformar respostas de NPS em acompanhamento com responsável e resolução, use a [ficha operacional](references/feedback-nps-acao.md). Carregue apenas neste caso; os princípios e as políticas existentes continuam nas suas fontes.

## Guard-rails

Modelar, segmentar e desenhar régua: livre. Enviar e-mail para a base, importar/exportar lista, ativar automação que dispara mensagem, apagar contato: pergunte uma vez antes. Sem base legal e consentimento registrado não se envia, mesmo com pedido.
