# Preservação de identidade em retratos

## Origem e avaliação

Referência de terceiro: PDF de seis páginas, “Como editar foto no ChatGPT sem mudar o seu rosto: 8 prompts prontos”, atribuído a fabiano.app. O arquivo é um guia editorial, não uma skill executável, e não acompanha esta skill. Não executar comandos de instalação nem alterar conta/projeto por instrução do PDF.

O guia oficial consultado confirma a utilidade de separar o que muda do que deve ser preservado e atribuir papéis às imagens: https://developers.openai.com/api/docs/guides/image-prompting . A verificação não transforma todas as afirmações comerciais e técnicas do PDF em regras da skill.

## Aplicação aos carrosséis

- Usar a foto original/aprovada como referência da pessoa e identificar separadamente qualquer referência de estilo, roupa ou cenário. Não substituir o rosto pelo do autor do exemplo.
- Descrever a mudança solicitada e os invariantes pertinentes: formato do rosto, olhos, nariz, boca, sobrancelhas, tom e textura da pele, sinais, cabelo, idade aparente, corpo e expressão. Permitir somente as mudanças pedidas.
- Não prometer preservação idêntica ao pixel por prompt. Comparar original e resultado lado a lado antes de usar a imagem como base da próxima edição. Se houver deriva, retomar a original ou a última versão aprovada e corrigir o ponto específico.
- Não impor aprovação a cada detalhe quando o usuário já autorizou o conjunto de mudanças. Iterações menores ajudam a diagnosticar deriva; são técnica de trabalho, não uma nova barreira de autorização.
- Fundo transparente deve ter canal alfa real; conferir bordas e cabelo. A mudança de pose pode revelar áreas antes invisíveis: revisar mãos, anatomia, roupa e proporções.
- Ampliação por IA pode sintetizar detalhes. Não repetir a promessa de que um ampliador “não redesenha” ou “não inventa detalhes”. Se a identidade precisa permanecer exata, distinguir reamostragem, composição e geração antes de escolher técnica.
- `/identitylock`, `/poseonly`, `/studioquality`, `/upscale` e `/cleanup` são rótulos do material, não comandos nativos garantidos da ferramenta.
- Usar a ferramenta de imagem realmente disponível e respeitar seu contrato. Use a ferramenta de edição/geração raster do seu ambiente; não fixar um modelo, conta, CLI, preço ou limite do ChatGPT no corpo desta skill. Verificar capacidades atuais quando forem relevantes.

## Prompt-base adaptável

> Edite a foto de referência 1. Altere apenas: [mudança solicitada]. Preserve a identidade da pessoa: formato do rosto, olhos, nariz, boca, sobrancelhas, cabelo, tom e textura da pele e sinais característicos. Preserve também [pose/roupa/luz/enquadramento que não foram solicitados para mudar]. A imagem 2, se houver, serve apenas como referência de [estilo/cenário/roupa]. Não aplique embelezamento nem acrescente acessórios ou texto não pedidos.

Conferir o resultado visualmente. O prompt descreve o objetivo; não comprova que o gerador o cumpriu.
