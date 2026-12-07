# Políticas de acesso e offboarding

Referência da skill `governanca-e-privacidade`. Abra quando a pergunta for "quem tem acesso a", "revoga o acesso", "alguém saiu", "2FA", "quem pode apagar isso".

Escrito à mão porque **toda skill pública de IAM assume AWS, Azure ou Okta**. A escala real aqui é outra: uma pessoa, alguns colaboradores, um drive compartilhado e um punhado de contas SaaS. O risco também é outro — e é maior, porque não existe camada que segure erro.

## O princípio que resolve 80%

**Acesso é por pessoa, com o menor papel que resolve, e sai no dia em que a pessoa sai.**

Conta compartilhada quebra os três: não dá para saber quem fez, não dá para dar menos, e não dá para revogar sem trocar a senha de todos.

## Inventário — o que existe e o que falta decidir

| Sistema | Como o acesso funciona | O que precisa ser decidido |
| --- | --- | --- |
| **WordPress / CMS** | papéis nativos (admin, editor, autor) | quantos admins? quem é só editor? 2FA ativo? |
| **Hospedagem** (painel + SSH) | conta + chave SSH | quem tem a chave? recovery codes fora do drive? |
| **Google Workspace** | conta do dono | há outras contas? delegação de caixa? |
| **GA4 / GTM / Search Console** | permissão por e-mail | acesso individual ou conta compartilhada? |
| **Data warehouse (ex.: BigQuery)** | ⚠️ chave de service account guardada em pasta compartilhada é o caso típico | rotacionar; usar login pessoal (`gcloud auth`) |
| **Meta Ads, Notion, outras SaaS** | conectores OAuth | revisão periódica de autorização |
| **Drive compartilhado** | permissão do Google Drive | quem pode apagar? há backup fora do Drive? |
| **Registro do domínio** (ex.: Registro.br) | conta do domínio | é o ativo mais crítico e o menos discutido |

Preencher a coluna do meio é a tarefa. Enquanto ela estiver vazia, não existe política — existe hábito.

### Script de terceiro é acesso ao site

Teste A/B, analytics, pop-up, chat e tag de anúncio rodam no navegador do visitante com a confiança do código próprio. Em 16/11/2026 um terceiro explorou falha do Optimizely Experimentation e escreveu JavaScript malicioso no "Project JavaScript" de projetos de clientes, servido pelo CDN oficial: segundo a Report URI (que vende monitoramento de scripts), 188 snippets de 178 organizações, com troca de carteira de cripto e captura de cartão digitado em campo próprio ([status da Optimizely](https://status.optimizely.com/) · [análise da Report URI](https://blog.report-uri.com/worlds-largest-brands-infected-with-malware-via-optimizely/) · [notícia no Club Martech](https://clubmartech.com.br/noticias/optimizely-malware/)). Regras que saem daí:

- **Inventário de scripts de terceiros** do site com: quem pediu, para quê, quem pode editar o código no painel do fornecedor (usuários, tokens de API, integrações com escrita) e data da última revisão. Entra na rotina trimestral abaixo; script sem dono sai.
- **Conta de fornecedor de tag com permissão de escrita** recebe o mesmo tratamento de painel do site: 2FA, acesso individual, revogação no offboarding, troca de credencial após incidente do fornecedor.
- **CSP** limitando origem de script (`script-src`) e destino de dados (`connect-src`), sem `unsafe-eval` quando possível, com relatório ligado. Fornecedor que exige `unsafe-eval` é risco a registrar.
- Campo de cartão só em iframe do meio de pagamento, nunca em campo do próprio site.
- Em incidente do fornecedor: abrir o código personalizado de cada projeto, procurar o que não foi escrito pela equipe e tratar sessão e cartão do dia como potencialmente expostos.

## Os quatro papéis que bastam

Não invente matriz de 12 perfis. Para uma operação deste tamanho:

| Papel | O que pode | Exemplo |
| --- | --- | --- |
| **Dono** | tudo, inclusive faturamento e domínio | fundador. **Uma pessoa** |
| **Operador** | publica, edita, mexe em conteúdo e campanha | quem produz |
| **Colaborador** | cria rascunho, não publica | freelancer de conteúdo |
| **Leitor** | vê relatório e acervo | consultor, parceiro |

Regra: quem não precisa publicar, não recebe permissão de publicar. Colaborador com acesso de admin é o padrão de falha mais comum em WordPress.

## O que exige 2FA sem exceção

Domínio · hospedagem · Google Workspace · WordPress admin · qualquer conta com meio de pagamento.

Perder o domínio ou a conta de e-mail é o único cenário que derruba a operação inteira e não tem desfazer rápido — o e-mail é o que recupera todo o resto.

## Offboarding — o checklist que ninguém faz na hora

É o ponto que mais falha, porque acontece num dia atarefado. **No mesmo dia:**

1. Remover do **Drive compartilhado** (é onde está tudo).
2. Remover do WordPress — ou rebaixar para leitor, se o histórico de autoria precisa ficar.
3. Remover de GA4, GTM, Search Console, Meta, Notion.
4. **Rotacionar** o que estava na máquina dela: chave SSH, `.env`, token de API, senha compartilhada.
5. Suspender a conta de e-mail (não apagar — transferir a caixa).
6. Conferir se algum automação ou workflow roda com a credencial dela.

O passo 4 é o que se esquece. Remover o acesso não invalida a chave que já foi copiada.

## Rotina trimestral, 20 minutos

- Listar acesso por sistema e comparar com quem trabalha aqui hoje.
- Conferir 2FA nos cinco críticos.
- Revisar conector OAuth autorizado (Google, Notion, Meta e demais SaaS) e revogar o que não se usa.
- Confirmar que existe **um** backup fora do Google Drive.
- Rodar um scanner de segredos no repositório e no acervo compartilhado (ex.: gitleaks, trufflehog) e exigir resultado zero.

## Backup — o acesso que protege de você mesmo

O Drive compartilhado não é backup: quem tem acesso pode apagar, e a lixeira tem prazo. O que precisa existir em cópia fora dele:

| O quê | Por quê |
| --- | --- |
| Material do curso (escopo, transcrições) | é o produto |
| Arquivos de marca | identidade e o registro do INPI |
| Banco e uploads do WordPress | o site inteiro |
| Camada de IA (skills, prompts, automações) | o que faz tudo isso operar |

Se o site já tem plugin de backup instalado (ex.: UpdraftPlus, All-in-One WP Migration), confirmar **para onde** ele manda e **quando foi o último** é diferente de saber que ele existe.

## Registro de acesso concedido

Uma linha por concessão, numa pasta de gestão com acesso restrito: quem · qual sistema · qual papel · quem autorizou · quando · quando revisar. Sem isso, "quem tem acesso a quê" é resposta de memória — e memória não sobrevive a seis meses nem a uma troca de time.
