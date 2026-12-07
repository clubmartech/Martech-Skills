# Inventário operacional de artefatos de IA

Use para artefatos reutilizados, compartilhados ou conectados a dados e sistemas. Reaproveite o catálogo, registro de automações ou inventário existente: acrescente os campos faltantes, sem criar registro paralelo.

## Ficha mínima

| Campo | O que registrar |
| --- | --- |
| Identificador e localização | link para a fonte canônica; não copiar credenciais ou dados sensíveis |
| Finalidade e escopo | tarefa atendida, usuários e ações previstas |
| Responsável | dono da manutenção, revisor e papel que autoriza uso conforme as regras vigentes |
| Versão | instrução/código, dependências e modelo/configuração quando conhecidos; marcar versão indisponível |
| Dados permitidos | classes e fontes autorizadas, finalidade, restrições de envio e retenção |
| Permissões | conectores e operações de leitura/escrita necessários; referência ao controle de acesso existente |
| Condição de uso | experimental, piloto, em uso ou desativado; evidência que sustenta a condição |
| Verificação | critérios, resultado, data e limitações da última avaliação |
| Revisão | próxima data ou gatilho de revisão e responsável |
| Interrupção e reversão | quem pode suspender, como revogar acesso e procedimento testado ou ainda pendente |

## Passagens de estado

Antes de piloto, conferir escopo, autorização, dados e acesso mínimo. Antes de uso ampliado, conferir avaliação da tarefa e mecanismo de interrupção; campo preenchido não equivale a aprovação. Mudança relevante de dados, permissões, modelo ou finalidade dispara revisão proporcional ao risco, sem inventar uma periodicidade universal.

Ao desativar, identificar dependentes, revogar os acessos pertinentes mediante autorização e registrar destino dos dados conforme a política vigente. Não declarar reversão testada se só foi descrita.

## Saída e fronteira

Entregar ficha, lacunas, riscos e ações com responsável. Avaliação de qualidade e piloto pertencem à skill `ia-aplicada`; políticas de acesso, segredos e privacidade continuam nas fontes existentes. Inventário não concede permissão, não autoriza envio de dados nem certifica conformidade.

