# Martech Skills · Club Martech

Métodos do Club Martech empacotados como **skills** para assistentes de IA que trabalham com arquivos (Claude Code, Codex e outros que leem `SKILL.md`). Cada pasta traz o `SKILL.md` com o método e, quando precisa, `references/` e `scripts/`.

São as mesmas skills da seção **Galeria › Skills** do [Cortex](https://cortex.clubmartech.com.br), a área do aluno da formação.

## Como instalar

**Claude Code**: copie a pasta da skill para `~/.claude/skills/` (vale em todos os projetos) ou para `.claude/skills/` dentro do projeto.

```bash
git clone https://github.com/clubmartech/Martech-Skills.git
cp -R Martech-Skills/skills/padrao-de-utm ~/.claude/skills/
```

**Codex**: copie a pasta para `~/.codex/skills/` (ou para `.agents/skills/` no projeto) e reinicie a sessão.

Depois peça a tarefa em linguagem comum ("padroniza as UTMs desta campanha"): o assistente encontra a skill pela descrição.

## Skills

| Skill | O que faz |
| --- | --- |
| [`arquitetura-de-receita`](skills/arquitetura-de-receita) | Arquitetura de receita: refaça a conta da campanha e veja quanto sobra de verdade |
| [`automacoes-integracoes`](skills/automacoes-integracoes) | Automações e integrações: ache o template antes de montar o fluxo do zero |
| [`carrossel`](skills/carrossel) | Carrossel: planeje a sequência inteira, da capa que nomeia a dor ao CTA |
| [`crm-lifecycle`](skills/crm-lifecycle) | CRM e ciclo de vida: desenhe a base e a régua antes de escolher a ferramenta |
| [`dados-e-metricas`](skills/dados-e-metricas) | Dados e métricas: responda com o número certo e diga o que ele não prova |
| [`email-html`](skills/email-html) | E-mail HTML: monte modelos que não quebram no Gmail, no Outlook e no modo escuro |
| [`estilos-de-copywriting`](skills/estilos-de-copywriting) | Estilos de copywriting: aplique o método de grandes copywriters sem caricatura |
| [`exigencia-de-evidencia`](skills/exigencia-de-evidencia) | Exigência de evidência: troque o achismo pela lista de números que decide |
| [`ferramentas-html`](skills/ferramentas-html) | Ferramentas HTML: crie calculadoras e geradores embutíveis sem quebrar o site |
| [`funil-isca-digital`](skills/funil-isca-digital) | Funil de isca digital: monte material, captura e entrega com aprovação humana no meio |
| [`ganchos-de-video`](skills/ganchos-de-video) | Ganchos de vídeo: abra o vídeo com um motivo para ficar e cumpra a promessa |
| [`google-ads-operacao`](skills/google-ads-operacao) | Google Ads na prática: escolha o lance certo e pare de culpar o algoritmo |
| [`governanca-e-privacidade`](skills/governanca-e-privacidade) | Governança e privacidade: decida base legal, retenção e acesso antes de coletar |
| [`ia-aplicada`](skills/ia-aplicada) | IA aplicada: decida onde a IA entra, como avaliar e quanto custa por entrega |
| [`infograficos`](skills/infograficos) | Infográficos: escolha a estrutura certa antes de pensar em decoração |
| [`marketing-conversacional`](skills/marketing-conversacional) | Marketing conversacional: desenhe um bot de WhatsApp que resolve e passa para humano |
| [`operacoes-marketing`](skills/operacoes-marketing) | Operações de marketing: escreva SOPs que as pessoas seguem de verdade |
| [`padrao-de-utm`](skills/padrao-de-utm) | Padrão de UTM: padronize os links de campanha antes que o GA4 embaralhe |
| [`pensamento-critico`](skills/pensamento-critico) | Pensamento crítico: estruture a decisão e mostre o raciocínio passo a passo |
| [`pesquisa-de-mercado`](skills/pesquisa-de-mercado) | Pesquisa de mercado: dimensione o nicho com fonte e data em cada número |
| [`processo-de-vendas`](skills/processo-de-vendas) | Processo de vendas: transforme venda em etapas com critério e número |
| [`redacao-editorial`](skills/redacao-editorial) | Redação editorial: escreva artigo, verbete e notícia com fonte e formato de casa |
| [`roteiro-motion-design`](skills/roteiro-motion-design) | Roteiro de motion design: escreva o áudio e a imagem juntos, beat a beat |
| [`seo-e-geo`](skills/seo-e-geo) | SEO e GEO: descubra qual camada da busca está quebrada antes de mexer |
| [`simplificacao-tecnica`](skills/simplificacao-tecnica) | Simplificação técnica: explique temas difíceis sem deixar de ser verdade |
| [`simulacao-de-consequencia`](skills/simulacao-de-consequencia) | Simulação de consequência: veja o que quebra quando a decisão dá certo |
| [`sintese-de-pesquisa`](skills/sintese-de-pesquisa) | Síntese de pesquisa: transforme entrevistas e comentários em temas com prova |
| [`stack-martech`](skills/stack-martech) | Stack martech: escolha ferramenta pelo trabalho a fazer, não pelo catálogo |
| [`triagem-de-restricao`](skills/triagem-de-restricao) | Triagem de restrição: separe o que trava o resultado do que só poderia melhorar |
| [`varredura-de-gargalos`](skills/varredura-de-gargalos) | Varredura de gargalos: olhe a operação inteira antes de sair corrigindo |

## Sugestões

Achou um erro ou sentiu falta de uma skill? Abra uma *issue* aqui ou use **Sugerir novo item** na Galeria do Cortex.

## Créditos e licenças de terceiros

- `varredura-de-gargalos`, `triagem-de-restricao`, `exigencia-de-evidencia`, `simulacao-de-consequencia` e `arquitetura-de-receita`: Teoria das Restrições (Eliyahu Goldratt, *A Meta*); a divisão da varredura em cinco grupos se inspira no mapa de Priscila Zillo Sobral (FIRE 2026). Textos escritos pelo Club Martech.
- `roteiro-motion-design/references/salve-o-gato.md`: estrutura de *Save the Cat!* (Blake Snyder), parafraseada e adaptada.
- `redacao-editorial/references/sinais-de-texto-ia.md`: adaptado de *Wikipedia:Signs of AI writing*, licença CC BY-SA 4.0; este arquivo segue sob a mesma licença.
- `ganchos-de-video/scripts/medir_roteiro.py`: adaptado de paullabs/roteiro-youtube, licença MIT (aviso no cabeçalho).
- `infograficos/assets/icones.json`: geometria dos ícones Lucide, licença ISC (`infograficos/assets/LICENSE-lucide.txt`).

## Uso

© Club Martech. Todos os direitos reservados, exceto os trechos de terceiros listados acima, que seguem as próprias licenças. Material de uso dos alunos da formação Club Martech; não redistribua nem revenda.
