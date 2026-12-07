---
name: governanca-e-privacidade
description: >-
  Governança, acesso, risco, qualidade de dados, LGPD e uso de imagem: base legal para e-mail e
  lead, consentimento e cookie, política e termos, retenção, direitos do titular, autorização de
  imagem, acesso e offboarding, catálogo leve de dados, segredo achado em acervo compartilhado.
  Roteia para as skills de LGPD e cookie. Use para "LGPD", "privacidade", "base legal",
  "consentimento", "cookie", "termos de uso", "dado pessoal", "posso usar essa imagem",
  "depoimento", "quem tem acesso a", "revogar acesso", "credencial", "vazou", "risco". NÃO use
  para o número em si (`dados-e-metricas`) nem infraestrutura de e-mail (`infra-web`).
---

# Governança, privacidade e risco

A pergunta é sempre a mesma: **quem pode tocar neste dado, com que base, por quanto tempo, e quem responde se der errado.**

## Onde as skills instaladas entram

| Assunto | Use |
| --- | --- |
| Base legal por atividade, ROPA, RIPD, DSAR, retenção, encarregado, transferência internacional, incidente, fornecedor, menores | plugin de LGPD (com artigo da lei citado) |
| Banner, Consent Mode, auditoria de cookie, tempo de vida, TCF, GPC, tag server-side | plugin de consentimento e cookie |
| Acessibilidade como obrigação | plugin WCAG + revisão de acessibilidade |
| Segurança do CMS | revisão de segurança |
| Fornecedor antes de contratar | avaliação de fornecedor + auditoria LGPD de fornecedor |

Essas skills foram escritas para projeto de software; quando o dado pessoal entra por formulário, newsletter, matrícula, comentário e ferramenta web, traduza o contexto — a árvore de decisão de base legal vale integralmente.

## As três decisões que precisam estar escritas

1. **Base legal do e-mail/newsletter** — consentimento ou legítimo interesse? Muda o formulário, o rodapé e o descadastro. Para lead de material gratuito, consentimento específico é o mais defensável.
2. **Retenção** — por quanto tempo fica quem baixou e nunca voltou? Sem prazo escrito, a resposta prática é "para sempre".
3. **Cookie e consentimento no site** — sem banner com bloqueio prévio, a coleta acontece antes do consentimento.

Cada decisão vira documento datado e é **decisão do usuário**; o assistente monta análise e recomendação.

## Qualidade de dados

Cinco perguntas para qualquer tabela ou relatório: **completo** (falta linha, falta dia?) · **consistente** (o mesmo número dá igual em dois lugares?) · **atual** (última carga?) · **único** (duplicata?) · **rastreável** (de onde veio, quem transforma?). Um **catálogo leve** — métrica → definição em uma frase → fonte → dono → última verificação — resolve a maior parte sem ferramenta.

## Segredo em acervo compartilhado

Enquanto não for resolvido, **nenhuma skill ou automação lê, copia ou transmite** o arquivo. Ação correta: mover para gerenciador de senhas e **rotacionar** — mover sem rotacionar não resolve, porque o segredo já esteve replicado em toda máquina com acesso.

## Procedimento complementar

Quando precisar inventariar prompts, agentes e automações de IA e revisar seu ciclo de uso, use a [ficha operacional](references/inventario-artefatos-ia.md). Carregue apenas neste caso; os princípios e as políticas existentes continuam nas suas fontes.

## Referências

| Se a pergunta é… | Abra |
| --- | --- |
| "posso usar essa imagem?", depoimento, rosto em peça, imagem de IA que lembra alguém | [`references/uso-de-imagem.md`](references/uso-de-imagem.md) |
| "quem tem acesso a", revogar, alguém saiu, 2FA, backup, script de terceiro no site | [`references/politicas-de-acesso.md`](references/politicas-de-acesso.md) |
| termos de uso, reembolso, arrependimento, renovação, obra de terceiro, ECA Digital (serviço de acesso provável por menores) | [`references/contratos-e-consumidor.md`](references/contratos-e-consumidor.md) |
| revisar um app, ferramenta, add-on ou webhook antes de abrir ao público: falhas de segurança comuns em app feito com IA, LGPD, consumidor, sorteio e lojas | [`references/checklist-apps-seguranca-e-conformidade.md`](references/checklist-apps-seguranca-e-conformidade.md) |


## Guard-rails

Analisar, mapear, redigir minuta e recomendar: livre. Publicar política ou termo, ativar banner, alterar permissão, apagar dado de titular, declarar conformidade: pergunte antes — e as três primeiras são decisão do usuário. Esta skill organiza a prática e cita a lei; **não é parecer jurídico** — decisão de risco relevante, contrato, incidente com autoridade e processo pedem advogado.
