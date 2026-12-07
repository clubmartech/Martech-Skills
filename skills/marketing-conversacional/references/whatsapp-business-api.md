# WhatsApp Business API

Referência da skill `marketing-conversacional`. Abra quando o assunto for WhatsApp como canal: opt-in, template, janela, custo, BSP, bloqueio de número.

Escrito à mão porque **nenhuma skill pública cobre isto de forma confiável**: o que existe é wrapper de MCP de terceiro ou bot em WhatsApp Web — e WhatsApp Web automatizado **viola os termos da Meta e derruba a conta**. No Brasil o WhatsApp não é um canal a mais, é frequentemente o canal.

⚠️ **Preço, categoria e limite mudam com frequência.** Antes de orçar ou prometer, consulte a documentação oficial da Meta **na data**. Nada nesta página substitui essa checagem.

## As regras que governam o canal

| Regra | O que significa na prática |
| --- | --- |
| **Opt-in explícito** | precisa de consentimento para receber mensagem no WhatsApp, registrado com data, origem e finalidade. Lista comprada ou raspada não entra |
| **Janela de 24 horas** | depois que a pessoa manda mensagem, você responde livremente por 24h. Fora dela, **só template aprovado** |
| **Template com aprovação prévia** | texto submetido à Meta e aprovado por categoria. Reprovação é comum em texto promocional mal enquadrado |
| **Categorias de mensagem** | utilidade · autenticação · marketing · serviço. Cobradas de forma diferente, e marketing tem mais restrição |
| **Cobrança por conversa** | o custo é por janela de conversa iniciada, não por mensagem. Fluxo que reabre conversa sem necessidade queima orçamento |
| **BSP no meio** | o acesso costuma ser via provedor (Meta Cloud API direta, Twilio, Zenvia, 360dialog). O BSP define preço, SLA e limite |
| **Qualidade do número** | taxa de bloqueio e denúncia derruba a nota e reduz o limite de envio. Recuperar é lento e às vezes não acontece |

**Regra de bolso:** WhatsApp é para conversa **iniciada pela pessoa** ou para mensagem que ela **espera**. Disparo em massa de promoção é o caminho mais curto para o número ser bloqueado — e o número é o ativo.

## Opt-in que sustenta

O opt-in do WhatsApp é mais exigente que o de e-mail, porque o canal é mais íntimo. O que precisa ficar registrado:

| Campo | Por quê |
| --- | --- |
| Número | o identificador |
| Data e hora | prova de quando |
| Origem | qual formulário, qual página, qual ferramenta |
| Finalidade declarada | o que a pessoa aceitou receber — e só isso pode ser enviado |
| Texto exibido no momento | o que estava escrito ao lado da caixa de aceite |

Base legal e retenção: skill `governanca-e-privacidade`. Consentimento para "receber novidades" não autoriza envio de promoção — finalidade declarada limita o uso.

Saída fácil é obrigatória: a pessoa precisa poder sair respondendo uma palavra, e sair tem que funcionar de verdade.

## Custo — como estimar antes de ligar

Peça ao BSP o preço por conversa **por categoria** e monte a conta por unidade de trabalho:

```
custo por conversa útil = preço da conversa (categoria)
                        + tokens do LLM por turno × turnos médios
                        + custo do BSP (mensalidade ou por número)
```

E compare com o valor da conversa: quantas conversas geram uma venda? Sem essa segunda metade, o canal parece caro ou barato por acaso. Ver a skill `ia-aplicada` para a parte de custo de IA.

Fluxo mal desenhado que **reabre conversa** é o erro que mais custa: cada reabertura é uma conversa nova cobrada.

## Templates — o que passa e o que reprova

| Tende a aprovar | Tende a reprovar |
| --- | --- |
| confirmação, lembrete, atualização de status | promoção sem contexto de relacionamento |
| retomada de algo que a pessoa começou | linguagem de urgência artificial |
| resposta a solicitação | conteúdo que parece spam ou corrente |
| variável em posição clara (`{{1}}`) | template com variável no início da frase, sem contexto |

Submeta com o exemplo preenchido — template genérico com variável solta é o motivo mais comum de reprovação.

## Templates prontos de automação, e a armadilha neles

Antes de desenhar do zero, procure num acervo de templates de automação (o da sua ferramenta ou uma biblioteca pública de workflows).

⚠️ **Muitos templates públicos usam biblioteca não oficial** (WhatsApp Web automatizado, `whatsapp-web.js` e similares). Isso viola os termos e derruba a conta. Ao adaptar um template, **verifique qual nó ele usa antes de ativar** — só Cloud API da Meta ou BSP oficial.

## Antes de ligar em produção — pergunte

Enviar mensagem para pessoa real, submeter template à Meta, conectar número ou BSP: são gatilhos de pergunta antes de agir — fica público e envolve dado de outra pessoa.

O que não pede pergunta: desenhar o fluxo, escrever o template, estimar custo, testar com o próprio número.

Uma coisa não é pergunta, é limite: **disparo sem opt-in registrado não acontece**, e biblioteca não oficial não é usada. Não porque o assistente é porteiro — porque o custo cai sobre o número e a marca do usuário, e não tem desfazer.
