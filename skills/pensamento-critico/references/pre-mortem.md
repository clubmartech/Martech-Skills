# Pré-mortem — o protocolo da inversão

Post-mortem é a reunião depois que deu errado. Pré-mortem é a mesma reunião, feita antes, e custa infinitamente menos. É a forma operacional do modelo **Inversão** da tabela do `SKILL.md`.

O exercício é simples e desconfortável: **imagine que isto já foi lançado e fracassou.** Não "pode ter problemas" — fracassou. Agora explique por quê. A mudança de tempo verbal é o truque: "o que pode dar errado?" gera lista morna; "por que isso deu errado?" força o cérebro a construir causas plausíveis.

## Quando vale, e quando é teatro

| Vale | Não vale |
| --- | --- |
| Lançar oferta, turma, página de vendas, ferramenta do site | Publicar um artigo a mais no blog |
| Automação que passa a rodar sozinha todo dia | Teste barato, com flag, reversível em uma hora |
| Mudança que toca dado de aluno ou de lead | Decisão que já está tomada e não muda com achado nenhum |
| Compromisso público (data anunciada, promessa de entrega) | Coisa pequena, local e fácil de desfazer |

Quando a decisão já está tomada e nenhum achado a mudaria, diga isso em vez de rodar o ritual.

## Antes de começar

Leia o contexto do negócio — os riscos mais reais quase sempre vêm do que já foi decidido e do que já foi tentado: o registro de decisões e o estado atual do projeto, onde existirem.

Se a descrição for vaga demais para gerar risco específico, pergunte três coisas antes de continuar: **quem usa**, **o que muda para essa pessoa**, e **o que precisa ser verdade para funcionar**. Pré-mortem genérico não serve para nada.

## Os seis ângulos

Nem todos rendem em todo caso — não force. Dois riscos reais valem mais que dez inventados para preencher lista.

**1. Adoção** — ninguém usa. A pessoa descobre que existe? Precisa mudar um hábito? Compete com um jeito que já funciona e é mais rápido? Aparece em ferramenta publicada que ninguém acha e em material rico que ninguém baixa.

**2. Escopo** — é maior do que parece. Casos de borda que viram tela nova, estado de erro, migração de dado, o que acontece com quem já está no meio do fluxo antigo. A ferramenta HTML que "é só um formulário" costuma morar aqui.

**3. Dado e privacidade** — dado pessoal, consentimento, retenção, compartilhamento com terceiro. Se a resposta a *"quem eu teria que avisar se isso vazasse"* envolve aluno, cliente ou jurídico, é risco alto por definição. Régua na skill `governanca-e-privacidade`.

**4. Efeito colateral** — melhora uma métrica e piora outra. É o risco mais caro e o menos previsto. Reduzir atrito no cadastro pode aumentar lead ruim; aumentar volume de publicação pode derrubar a qualidade que sustenta a autoridade. É a Lei de Goodhart chegando pela porta dos fundos.

**5. Dependência** — precisa de outro fornecedor, de aprovação, de uma conta que ainda não existe, de dado que ainda não é coletado. Cada dependência é uma data fora do seu controle. Integração e conector entram aqui — confira a documentação de cada um.

**6. Reversibilidade** — se der errado, dá para voltar? Migração de dado, mudança de preço anunciada e comunicação pública são difíceis de desfazer. Note que isto é o item 6 da checklist de decisão do `SKILL.md`: custo de reverter.

## Formato da saída

```markdown
## Se isto fracassar, a causa mais provável é…
<Uma frase. A hipótese mais forte entre todas as levantadas.>

## Riscos

| # | Risco | Ângulo | Gravidade | Como verificar antes |
|---|---|---|---|---|
| 1 | <o que dá errado> | adoção/escopo/dado/colateral/dependência/reversibilidade | alta/média/baixa | <a verificação concreta> |

## O que verificar antes de seguir
<Três a cinco itens, em ordem. Cada um executável em uma semana ou menos: uma conversa, uma consulta ao banco de dados, uma pergunta ao jurídico, cinco minutos com um aluno.>

## O que mudaria a decisão
<O achado que faria valer a pena adiar, cortar escopo ou matar a ideia.>
```

A última seção é a que separa pré-mortem honesto de ritual. Se nenhuma descoberta possível mudaria a decisão, a decisão já estava tomada.

## Calibragem

**Gravidade é probabilidade × custo de reverter**, não drama. Risco improvável e irreversível é mais grave que provável e fácil de corrigir.

**Cada risco precisa virar uma verificação.** Risco sem verificação é preocupação, e preocupação não entra em plano. Se não dá para escrever como verificar, o risco está vago demais.

**Não trate a ideia como ruim.** O objetivo não é matar a ideia, é lançá-la sabendo onde ela pode quebrar. Bom pré-mortem costuma terminar com a ideia aprovada e melhor.

## Quando usar a versão de engenharia

Para plano técnico com CI, canário, rollback e SLA, a skill `thinking-pre-mortem` (externa, em inglês, invocação manual) tem o protocolo em linguagem de engenharia. Esta aqui é a de marketing e negócio.
