# AIO — a marca como entidade que o modelo reconhece

Referência da skill de visibilidade em busca. Abra quando a IA não souber quem a marca é, errar o que ela faz, confundi-la com outra, ou quando o pedido citar "presença em IA", "Wikipedia", "Wikidata", "entidade", "menção de marca", "o ChatGPT fala mal/errado de nós".

É a camada mais lenta e a que menos se controla. Também é a que sustenta todas as outras: um modelo que não reconhece a entidade não cita a fonte com confiança, e uma resposta genérica sobre o tema sempre vence uma resposta específica sobre um nome que ele não conhece.

## O que "ser entidade" significa na prática

Não é aparecer. É **ser desambiguado**: o modelo precisa saber que este nome corresponde a esta coisa, que faz isto, neste lugar, ligada a estas pessoas e a estes temas.

| Sinal | O que faz por você |
| --- | --- |
| Nome usado de forma idêntica em todo lugar | evita que duas grafias virem duas entidades |
| Descrição de uma linha repetida sem variação | fixa o que a entidade é |
| Categoria explícita ("escola de X", "ferramenta de Y") | dá o nó do grafo em que a entidade se encaixa |
| Ligação a pessoas nomeadas | pessoa reconhecida empresta reconhecimento |
| Presença em fonte de terceiro que o modelo já confia | a menção que não é sua vale mais que a sua |
| Repetição ao longo do tempo | uma aparição é ruído; recorrência é padrão |

## Onde o rastro se constrói

Em ordem de custo crescente, não de valor:

1. **O próprio site**, com `Organization`/`Person` marcados e `sameAs` apontando para todos os perfis oficiais. É o que amarra os pedaços.
2. **Perfis públicos** (redes, diretórios de mercado, catálogos de ferramentas): a mesma descrição, o mesmo nome, o mesmo endereço de site. Divergência aqui é a causa mais comum de entidade partida.
3. **Repositórios públicos e documentação aberta**, quando a operação produz software ou dado — ficam indexados por muita gente.
4. **Comunidades e fóruns onde a pergunta acontece.** Participação real, assinada, útil. Não é para plantar menção: é onde a linguagem do público é aprendida, e o que se responde ali circula.
5. **Veículos de terceiro** (imprensa de nicho, podcast, artigo convidado, relatório citável). Caro e lento; é o que mais move.
6. **Enciclopédia e base de dados aberta.** Só com **notabilidade real e cobertura independente**.

## O limite que não se cruza

Enciclopédia colaborativa e base de dados aberta têm regra de conflito de interesse e critério de notabilidade próprios.

- **Não crie verbete da própria marca**, nem peça a terceiro que crie em seu nome. Verbete autopromocional é removido e deixa registro público — o tiro sai pela culatra.
- **Não edite o que fala de você.** Se houver erro factual, use o canal de discussão da própria plataforma e declare o vínculo.
- Se a marca ainda não tem cobertura independente, ela não é notável **ainda**. O caminho é produzir o que gera cobertura, não fabricar o registro.
- Diretório e catálogo de mercado aceitam cadastro do próprio dono — esses são legítimos. A diferença é a regra da plataforma, e ela está escrita.

Qualquer edição em propriedade de terceiro é ação externa: **pergunte antes**.

## Consistência — o trabalho chato que rende

Faça o inventário uma vez e mantenha:

| Campo | Regra |
| --- | --- |
| Nome | grafia única, inclusive maiúsculas e separadores |
| Descrição curta | uma frase, idêntica em todos os perfis |
| Categoria | a mesma palavra em todos |
| URL canônica | sempre a mesma versão (com ou sem `www`, com ou sem barra final) |
| Pessoas ligadas | mesmo nome, mesmo cargo, mesmos perfis |
| Logotipo | mesmo arquivo |

Uma descrição diferente por perfil não é variedade: é ambiguidade que o modelo vai resolver do jeito dele.

## Medir

| Pergunta | Como |
| --- | --- |
| O modelo sabe quem somos? | pergunte "o que é <nome>" em cada gerador, sem contexto, em sessão limpa; registre a resposta e a data |
| Acerta o que fazemos? | compare com a descrição oficial; anote cada erro específico |
| Confunde com outra marca? | procure o nome sozinho e com a categoria |
| Onde nos menciona? | varredura de menções (`/geo brands`) e busca manual pelo nome fora do próprio domínio |

Refaça em janelas fixas (trimestral serve) e guarde o histórico. O ganho aqui aparece em meses, não em dias — sem registro antigo não há como saber se melhorou.

## Expectativa honesta

Não existe botão para entrar em dado de treino, nem prazo para o modelo aprender. O que existe: publicar fato verificável, manter nome e descrição estáveis, aparecer onde a discussão acontece e insistir. Quem promete "colocar sua marca no ChatGPT" está vendendo o que não controla.
