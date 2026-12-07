# Piloto de detector de interface

Protocolo para avaliar um detector de interface sem trocar o QA existente.

1. Escolha uma ferramenta local existente e um defeito ou critério verificável. Preserve a versão inicial; não injete código de modo live em produção.
2. Reutilize o contexto do projeto e os tokens do design system existentes. Não crie PRODUCT.md ou DESIGN.md concorrentes; se exigidos por uma ferramenta, use referências aos canônicos e confira o que o fornecedor realmente lê.
3. Antes de instalar Impeccable, confira licença, versão, instalador, hooks e tráfego externo. Se as suas skills são replicadas por um instalador, respeite-o; nunca execute instalador de terceiros por cima de arquivos gerados. Avalie primeiro o detector isolado em checkout de teste.
4. Registre a revisão atual e depois a do detector, na mesma versão. Pela documentação do projeto, detect pode analisar fonte e URL; regras que precisam de render exigem a URL local. Revalide comandos na versão escolhida antes de executar.
5. Compare desktop e celular, teclado, foco, overflow, estados vazio/erro/sucesso e movimento reduzido quando aplicável. Para cada achado: alvo, evidência, severidade P0–P3, medição ou julgamento, correção e reteste.
6. Registre falsos positivos e exceções justificadas pelos tokens da marca. Não troque fonte aprovada só para eliminar um alerta.
7. Adote apenas se houver ganho comprovado frente ao QA existente. Declare versão e custo de manutenção. Preserve a revisão independente e o teste funcional.

Fonte oficial para conferir comandos, diferenças entre fonte e render, hooks e exceções: https://github.com/pbakaus/impeccable#readme

Passagem à revisão independente: versão antes/depois, URL local ou capturas, achados dos dois métodos, exceções e resultados de reteste. Ausência de piloto executado permanece pendência, nunca aprovação.
