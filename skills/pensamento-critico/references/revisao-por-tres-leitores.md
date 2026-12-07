# Revisão por três leitores — a crítica antes do público

O feedback que mais dói é o que chega depois que o documento saiu da sua mão: o aluno aponta o que era óbvio, quem executa descobre que não dá, e o número não fecha — tudo em público.

Este protocolo antecipa a cena. Passe o documento por **três leitores exigentes e genuinamente diferentes**, leia a crítica em particular, corrija, e chegue na conversa com as objeções já respondidas.

Serve para: proposta de oferta, roteiro de aula, plano de canal, briefing de campanha, página de vendas, plano de automação, apresentação, qualquer documento que vai para outra pessoa.

## Antes de ler o documento

Leia o contexto do negócio (estado atual, metas e decisões registradas, onde existirem). A crítica muda completamente quando se sabe qual número o negócio persegue, para quem vende e o que já foi tentado. Sem isso, a revisão sai genérica — e vale avisar que saiu.

## Os três leitores

O erro que mata o resultado é escrever três variações da mesma crítica com rótulos diferentes. Se os três apontam "faltou métrica", dois não estão fazendo o trabalho deles.

### 1. O aluno cético — o que quebra na mão de quem usa

**Procura:** suposição sobre comportamento apresentada como fato. Promessa que só se cumpre para quem já sabe do assunto. Jargão institucional no lugar do problema real. Passo que exige ferramenta paga, acesso ou tempo que ele não tem. Pesquisa citada que não sustenta a conclusão.

**A pergunta que ele sempre faz:** *"isso resolve o quê no meu trabalho na segunda-feira?"*

**Ignora:** viabilidade técnica, tamanho de mercado, elegância da estrutura.

**Como fala:** cético sobre afirmação não sustentada, curioso sobre a evidência. Fala do caso concreto dele, não de "o mercado".

### 2. Quem executa — o que é impossível ou caro de fazer

**Procura:** ambiguidade que vira decisão dele por omissão. O que parece uma peça e são seis. Passo sem responsável, sem prazo e sem o que fazer quando falha. Dependência de ferramenta, acesso ou conta que ninguém conferiu. Número que não dá para instrumentar. Trabalho recorrente disfarçado de trabalho único.

**A pergunta que ele sempre faz:** *"isso vale para todos os casos ou só para o caminho feliz?"*

**Ignora:** posicionamento, narrativa, se a oportunidade é grande.

**Como fala:** literal e direto. Sem hipérbole. Quando não entende, pergunta em vez de supor.

### 3. Quem responde pelo número — o que não se sustenta como aposta

**Procura:** o custo de oportunidade. Por que agora e não no próximo trimestre. Qual número do negócio isso move, e quanto. O que sai do plano para isto entrar. O que acontece se der errado. Risco jurídico, de LGPD e de imagem.

**A pergunta que ele sempre faz:** *"se isso funcionar perfeitamente, o que muda no resultado?"*

**Ignora:** detalhe de execução, nome de ferramenta, como a tela se comporta.

**Como fala:** impaciente e sintético.

## Formato da saída

Para cada leitor, **no máximo cinco pontos**, do mais grave para o menos grave:

```markdown
**<Título curto do furo>**
Onde: <trecho ou seção do documento>
Problema: <o que está errado ou faltando, em uma ou duas frases>
Pergunta que eu faria: "<a pergunta, com a voz desse leitor>"
Como resolver: <o que mudar, concreto>
```

A "pergunta que eu faria" é o elemento mais útil da saída inteira: transforma observação abstrata em algo que dá para ensaiar.

Feche com dois blocos curtos:

**O que eu corrigiria primeiro** — um a três itens: os que aparecem em mais de um leitor ou que derrubam o documento sozinhos. Sobreposição entre leitores é o sinal mais forte de que algo está de fato quebrado.

**O que está bom e não precisa mexer** — no máximo dois itens. Não é gentileza: depois de quinze críticas a tentação é refazer tudo, inclusive o que estava certo.

## Calibragem

Duro no conteúdo, neutro no tom. Específico o bastante para ser acionável: *"a seção de métricas está fraca"* é inútil; *"a meta de 20% não tem baseline, então não dá para saber se é ambiciosa ou trivial"* é acionável.

**Não invente problema para preencher cinco pontos.** Se há dois furos reais, aponte dois. Revisor que sempre acha cinco ensina a pessoa a ignorar a lista.

**Não reescreva o documento.** O autor responde pelo texto; o trabalho aqui é mostrar onde ele quebra.

**Prova rápida de que os três estão separados:** troque o rótulo de duas críticas de lugar. Se o texto continua fazendo sentido, elas não estão diferenciadas o suficiente — reescreva ou corte.

## Variante: leitor frio

Os três leitores acima **leem o contexto do negócio antes**. Nenhum deles responde à pergunta que o leitor real faz: "entendo isto sem saber nada do que o autor sabe?". O leitor frio testa isso, com quem não tem contexto nenhum.

Serve para texto longo que vai para quem não conhece o assunto: artigo, verbete, notícia, copy de página. Não serve para post curto.

**Receita**

1. **Preveja 5 a 10 perguntas reais** que o leitor-alvo faria sobre o texto (ou use as do briefing). Perguntas que o texto promete responder, não as que o autor gostaria de ouvir.
2. **Rode o leitor frio.** Um subagente de contexto limpo (ou uma sessão nova) recebe **só o texto e as perguntas**: sem briefing, sem regras editoriais, sem contexto do negócio, sem a conversa que gerou o texto. Ele responde cada pergunta **citando o trecho que sustenta a resposta**; sem trecho, "o texto não responde".
3. **Auditoria de lacunas**, pelo mesmo leitor ou por outro: (a) o que o texto assume que o leitor já sabe; (b) premissas falsas ou não ditas; (c) contradições internas; (d) termo usado antes de ser definido.
4. **Reprovado** se ele errar uma resposta, não achar o trecho de uma pergunta que o texto deveria responder, ou apontar lacuna relevante. Corrija o texto e **repita com leitor novo**, no máximo **3 rodadas**. Persistindo, pare e escale: o problema deixou de ser redação e passa a ser tema, escopo ou fonte.

**Quem executa.** O teste exige criar um agente novo, então roda **na conversa principal (ou na skill de redação) que chama**, não dentro de um auditor com ferramentas só de leitura. O agente `revisor-editorial` participa assim: lista no laudo as perguntas previstas, registra o resultado do teste quando ele chega junto do texto e, sem ele, marca "leitor frio: não executado".

**Cuidados.** Não passe o briefing nem o resumo ao leitor frio: um fato que ele "adivinha" por contexto vazado esconde a lacuna. Resposta certa sem trecho que a sustente conta como erro. Se o texto cita fonte, o leitor frio não precisa abri-la; ele julga o que está na página.

## Isto não é a revisão editorial

Aqui se critica **o que o documento afirma e propõe**. Tom de voz, estrutura de artigo, uso de "a gente", título e meta description são outro trabalho: o agente `revisor-editorial` e a skill `redacao-editorial`. Texto que vai para o site passa pelos dois.
