---
name: marketing-conversacional
description: >-
  Marketing conversacional: WhatsApp Business API (opt-in, janela de 24h, template aprovado,
  cobrança por conversa, BSP), chatbot com um job só e saída para humano, qualificação por
  conversa, passagem para atendente com contexto, multicanal vs omnicanal e o limite da
  personalização. Use para "WhatsApp", "chatbot", "fluxo conversacional", "atendimento
  automatizado", "omnicanal", "hiperpersonalização", "template de mensagem", "BSP", "qualificar
  por conversa", "passar para atendente". NÃO use para bot de suporte com NLU
  (`cs-chatbot-design`), handoff de sessão (`handoff-sessao`), sequência de e-mail (`emails`), o
  anúncio (`ad-creative`) nem a automação técnica (`automacoes-integracoes`).
---

# Marketing conversacional — o canal que a pessoa já usa

No Brasil, mensagem não é um canal a mais: costuma ser **o** canal. E o que existe publicamente sobre ele é wrapper de terceiro ou bot que viola os termos da plataforma. Esta skill traz a regra do canal e o método de desenho.

## O que muda tudo no canal de mensagem

**Opt-in explícito é obrigatório** · fora da janela de 24h só passa **template aprovado** · a cobrança é **por conversa**, não por mensagem · **biblioteca não oficial derruba a conta**. Regra de bolso: mensagem é para conversa iniciada pela pessoa ou mensagem que ela espera. Preço e categoria mudam — confira a documentação da plataforma na data. Detalhe em [`references/whatsapp-business-api.md`](references/whatsapp-business-api.md).

## Desenhar o fluxo — a ordem que evita bot inútil

1. **Um job só.** Bot que tenta tudo não faz nada.
2. **As 10 perguntas reais**, com as palavras de quem pergunta. Fonte: o que já chegou. Não invente intents.
3. **Resposta de cada uma em uma mensagem.** Não cabe? O fluxo está errado ou a resposta é humana.
4. **Saída antes da entrada:** "falar com uma pessoa", "não era isso", "sair". Bot sem saída gera denúncia.
5. **Uma pergunta por turno.**
6. **Handoff com contexto.** Pedir tudo de novo é pior que não ter bot.
7. **Métrica antes de ligar:** contenção, abandono no fluxo, tempo até resposta útil, satisfação.

Erros que já custaram caro: menu com mais de 5 opções · mensagem longa para tela de celular · "não entendi" duas vezes seguidas sem oferecer humano · horário de atendimento não declarado.

## Multicanal × omnicanal

Multicanal: vários canais, cada um com sua memória — a pessoa se repete. Omnicanal: o contexto atravessa o canal. Omnicanalidade exige **identidade única e histórico compartilhado**, ou seja, o modelo de contato da skill `crm-lifecycle`. Sem isso, é vocabulário de apresentação: escolha **um** canal para fazer bem e registre a conversa em lugar consultável antes de prometer continuidade.

## Personalização: relevância × invasão

Baseada no que a pessoa **fez com você** é relevância; baseada no que você **descobriu sobre ela** soa invasivo. Teste: *se ela perguntasse "como você sabe isso?", a resposta é confortável?* Toda personalização precisa de base legal e finalidade declarada.

## Referências

| Se a pergunta é… | Abra |
| --- | --- |
| opt-in, template, janela de 24h, categoria, custo, BSP, bloqueio de número | [`references/whatsapp-business-api.md`](references/whatsapp-business-api.md) |


## Guard-rails

Desenhar fluxo, escrever template, estimar custo: livre. Enviar mensagem para pessoa real, submeter template, ativar bot em produção, conectar número ou BSP: pergunte antes. Nunca dispare sem opt-in registrado, nem use biblioteca não oficial — o risco é a conta da marca.
