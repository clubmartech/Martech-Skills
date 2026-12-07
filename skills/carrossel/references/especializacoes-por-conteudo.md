# Responsabilidades por tipo de conteúdo

Especializações de carrossel não são entradas genéricas para qualquer tarefa visual. Preservar o fluxo já existente e abrir somente o apoio necessário ao pedido.

| Tipo do pedido | Responsável principal | Apoio das duas novas skills |
| --- | --- | --- |
| Carrossel Instagram/LinkedIn | carrossel | estruturas: narrativa entre páginas; direção visual: ficha de cenas e aplicação dos estilos salvos |
| Infográfico, diagrama ou peça única de feed | infograficos | Nenhum acionamento automático; pode consultar um exemplo visual como referência, sem transferir o fluxo de carrossel |
| Capa de artigo, verbete ou notícia | imagens-de-destaque | Não aplicar efeitos/copy de capa de carrossel como padrão de thumbnail |
| Imagem avulsa, fotografia, busca, edição ou upscale | acervo-de-midia; imagegen quando houver geração/edição raster | Não assumir o pedido; ficha criativa de carrossel só se a imagem pertencer a uma sequência |
| Cores, fontes, logo ou autoria | identidade-de-marca e documentação do universo | Consumir os valores; não redefinir a identidade |
| Cards, fluxos, tabelas, bento, estados ou posição/dimensões | componentes-visuais-layout | Informar a função narrativa; anatomia e implementação continuam na skill existente |
| Artigo, verbete ou notícia em texto | redacao-editorial | Sem atuação das novas skills |
| Texto e legenda de canal social | skill do canal, como redator-instagram/redator-linkedin, quando disponível | Receber o argumento e devolver necessidades de extensão por página; não substituir voz ou checagem |
| Vídeo, Reels ou motion | fluxo de vídeo vigente; hyperframes como entrada de composição/render | Não transformar regras estáticas de carrossel em direção temporal |
| Apresentação ou documento | presentations ou documents e fluxo próprio | Não tratar slide de apresentação como página de carrossel |
| Página web ou ferramenta interativa | skill web do projeto ou sites, conforme pedido | Sem atuação automática |

## Contrato de passagem

1. A skill responsável pelo tipo de conteúdo mantém briefing, decisões e entrega final.
2. Em carrossel, estruturas define sequência e função de cada página; direção visual recebe essas funções e especifica a intenção da imagem.
3. Identidade resolve tokens; componentes-visuais-layout especifica componentes e posição; mídia/imagegen fornece os assets; o executor existente compõe.
4. Devolver ao responsável principal: decisões, fontes, restrições e artefatos. Não reiniciar a entrevista, não solicitar a mesma autorização e não abrir todas as skills por padrão.
5. Preferências dos modelos aprovados são contexto deste repertório, não obrigação de outros tipos de conteúdo. Publicação é uma autorização separada da criação local.

## Fontes e prioridade

Pedido e decisões atuais do usuário → fonte vigente de identidade/posição/método → especialização aplicável → exemplo e prompt salvo. A biblioteca de prompts e os JSONs desta pasta são referências de estilo, não substitutos das fontes normativas. Ao encontrar divergência em um prompt antigo, adaptar o prompt e preservar a fonte oficial.

Cada modelo salvo pertence ao universo de origem (marca institucional ou marca pessoal). Versões históricas e estudos mantêm seu status. Modelos excluídos do repertório não retornam por combinação de estilos.
