# Leitura por plataforma — vias permitidas, em ordem

[`estado-da-fonte`](estado-da-fonte.md) diz qual camada você tem (trecho, corpo, comentários, fala). Este arquivo diz **como chegar ao corpo** em cada plataforma sem contornar login, bloqueio nem limite de taxa. Registre numa nota do seu projeto quais ferramentas você tem e o resultado dos testes de cada via.

## Regras de rota

1. **Comece pela via mais simples que entrega o corpo**: leitura e busca do próprio runtime → API ou CLI oficial da plataforma → serviço de raspagem do projeto, sem modo furtivo → a pessoa exporta ou cola o material.
2. **A via seguinte só entra quando a anterior não serve**: indisponível, devolveu só trecho, formato inesperado. Não entra quando a anterior devolveu login, limite de taxa, bloqueio ou ocupado; aí a tentativa encerra e a fonte fica `falhou` ou `parcial` (ver a referência de erros de integração da skill `automacoes-integracoes`).
3. **Nome de plataforma ou link identifica a fonte, não dispara nada.** Não instala ferramenta, não faz login, não cria app, chave nem conta, não muda configuração. Quando a via legítima exigir uma dessas coisas, diga o que falta e quem providencia, entregue o que já foi lido em público e siga.
4. **Sessão emprestada não é via.** Copiar cookie do navegador da pessoa, usar navegador que disfarça automação, proxy residencial ou "modo furtivo" de raspagem são contorno, não leitura.
5. **Ritmo**: respeite o padrão de concorrência descrito em a referência de erros de integração da skill `automacoes-integracoes`, também quando vários agentes leem a mesma plataforma ao mesmo tempo.

## Por plataforma

| Plataforma | Via 1 | Via 2 | Quando não há via legítima | Cuidados |
| --- | --- | --- | --- | --- |
| Página web aberta | leitura do runtime | raspagem do projeto | página de login, verificação, cookies ou só a estrutura do app → `falhou` | resumo da ferramenta de leitura é trecho, não corpo |
| YouTube — fala | legenda **da faixa original** com `yt-dlp --skip-download --write-subs --write-auto-subs --sub-langs <idioma original> --sub-format vtt` | baixar o áudio e transcrever localmente | — | **nunca curinga de idioma** (`pt.*`, `all`): puxa dezenas de faixas traduzidas e leva 429. Legenda automática se declara "legenda automática, sem revisão" |
| YouTube — comentários | API de dados do YouTube, com chave do projeto | — | sem chave → comentários `falhou`, fala pode estar `ok` | contagem de comentários não é comentário |
| Reddit | API oficial com app registrado pela pessoa, credencial guardada num gerenciador de segredos | busca web `site:reddit.com` → só trecho, `evidência fraca` | acesso anônimo é bloqueado ("blocked by network security", 403) → `falhou`, nunca "ninguém discute isso" | árvore de comentários costuma vir incompleta; diga quantos níveis leu |
| GitHub | CLI ou API oficial (`gh`) | página pública | repositório privado sem acesso → `falhou` | issue e PR: leia os comentários, não só a descrição |
| X/Twitter | post público aberto pelo link | busca web → trecho | busca interna, timeline e respostas exigem login → `parcial` | post isolado legível não prova que as respostas foram lidas |
| LinkedIn | post ou vaga pública aberta pelo link | busca web → trecho | busca interna e perfil completo exigem login → `parcial` | — |
| Instagram, Facebook, TikTok | legenda do post público, quando a página entrega texto | conta própria: API ou MCP oficial da conta | conta de terceiros que exige login → `falhou` | descrição textual não é a imagem nem o vídeo |
| Podcast | transcrição oficial ou do feed | baixar o episódio do feed público e transcrever localmente | — | transcrição automática troca nome próprio: confira antes de citar |
| Avaliações (G2, Capterra, lojas de app) | página pública de avaliações | busca web → trecho | página com verificação → `falhou` | amostra enviesada para quem tem opinião forte; diga o período |

Plataforma fora da tabela segue as regras de rota. Se a única via exigir login, chave ou ferramenta nova, registre como pendência em vez de improvisar.
