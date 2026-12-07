# Padrões de motion em HTML — do beat ao piloto

Use quando um beat precisar de **uma ação visual que possa ser testada isoladamente**. Atribua uma função à cena, escolha um padrão e descreva o estado antes/depois. O piloto valida leitura e movimento; não substitui a tabela de roteiro, o componente final ou o vídeo renderizado.

| Função do beat | Padrão a adaptar | Exemplo original de aplicação | Limite |
| --- | --- | --- | --- |
| Abrir com contraste | Tipografia em cortes, palavra entrando por máscara | Reels sobre CRM: “Registrar” → “Priorizar” → “Agir”, com o verbo final legível sem áudio | O corte reforça sentido; não alternar luminosidade só para chamar atenção |
| Mostrar uma ação de produto | Cursor → ação → confirmação; comparação com elemento âncora | Validar uma UTM e destacar só o parâmetro corrigido | Interface real ou “simulação” visível; cursor animado não vira mecanismo de interação |
| Explicar um processo | Caminho traçado em sequência; cada nó muda de estado na chegada | Evento → fila → CRM: o próximo nó acende após a chegada do sinal | Rótulos e ordem continuam claros no quadro parado; conexão não implica volume ou causalidade |
| Fazer um dado legível | Régua fixa → traçado ou preenchimento → valor final | Mostrar a variação de uma série medida e segurar o último valor com unidade, período e fonte | Usar 2D e escala estável; lacuna não vira zero nem interpolação. Contagem animada não é série temporal |
| Mostrar o que compõe um objeto | Separar camadas e nomeá-las mantendo o registro espacial | Abrir um pacote em cabeçalhos e conteúdo para explicar o que viaja na rede | Só usar perspectiva se ajudar a entender a estrutura; rótulos não podem ocluir o objeto ou desaparecer no mobile |
| Transformar um símbolo | Traçado progressivo ou metamorfose com uma âncora visual | Uma linha contínua vira a silhueta de um funil no fim do capítulo | Reconhecimento no primeiro e último estados; selo ou assinatura só com asset autorizado e sem rebote no logo |

## Briefing reutilizável do piloto

1. Fixar objetivo, herói visual, destino, proporção, zona segura, texto/dado de entrada e tokens do projeto. Recompor em 9:16 ou 16:9, sem esticar a prancheta original. Não herdar a duração, as fontes ou as curvas do exemplo.
2. Descrever estado inicial → mudança principal → estado final legível. Por propriedade, definir trajetória, começo, chegada, easing, escalonamento e pausa de leitura. Para repetição, escolher **ciclo contínuo** ou **reinício intencional**; último quadro forte não garante emenda invisível.
3. Se o pedido incluir protótipo, pedir um HTML que abra sozinho com o meio mais simples: HTML/CSS/SVG para texto, dados e UI semânticos; Canvas 2D para desenho procedural ou profundidade simulada. Separar conteúdo/tokens, relógio e desenho. Uma função `renderAt(t)` deve reconstruir o quadro para `t` normalizado entre 0 e 1, sem depender de quadros anteriores. Aleatoriedade visual usa seed fixa e cálculo reproduzível. Se a entrega for offline, fontes e assets também precisam estar embutidos/localizados sem rede, ou usar alternativas de sistema.
4. Revisar em rodadas isoladas: primeiro leitura e composição; depois tempo/emenda; por fim identidade e exportação conforme o destino. Conferir início, ação principal, estado de leitura e fronteira do loop, no tamanho real. O mesmo instante visitado em ordens diferentes deve produzir a mesma imagem no mesmo ambiente. Validar dados, fonte carregada, recortes, contraste e texto legível sem movimento. Registrar o que foi realmente testado.

**Encaminhamento:** se o destino for vídeo, use o portão de integração no render da skill `producao-de-video` (piloto HTML com tempo determinístico). Para volume em página, use a escolha de meio web da skill `threejs-componentes`. Nenhum padrão desta referência é efeito homologado ou autorização para publicar.
