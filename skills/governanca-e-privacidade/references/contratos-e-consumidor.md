# Curso online, consumidor e direito autoral

Referência da skill `governanca-e-privacidade`. Abra quando o assunto for termos de uso, direito de arrependimento, reembolso, renovação, acesso vitalício, cobrança, ou uso de obra de terceiro no conteúdo.

**Não é parecer jurídico.** Organiza o que a operação precisa ter escrito e diz onde a dúvida vira caso de advogado. Escrito à mão porque não existe skill pública sobre CDC aplicado a curso online.

## Por que isto importa aqui

Uma escola online **vende curso para consumidor pessoa física, pela internet**. Isso ativa três regimes ao mesmo tempo: Código de Defesa do Consumidor, Marco Civil da Internet e direito autoral. Em operação pequena, é comum nenhum deles estar documentado.

## CDC — o que se aplica a curso vendido online

| Regra | O que significa na prática |
| --- | --- |
| **Direito de arrependimento — Art. 49** | compra fora do estabelecimento (site) dá **7 dias** para desistir, **sem motivo**, com devolução integral do valor pago |
| Informação clara e prévia — Art. 6º, III | preço total, o que está incluído, carga horária, formato, prazo de acesso e forma de suporte **antes** da compra |
| Oferta vincula — Art. 30 | o que a página promete integra o contrato. "Aulas práticas de cada ferramenta" na copy obriga a entregar |
| Publicidade enganosa — Art. 37 | promessa de resultado ("você vai faturar X") é o terreno mais arriscado |
| Cláusula abusiva — Art. 51 | proibir reembolso nos 7 dias, ou dar ao vendedor direito de mudar o produto unilateralmente, é nula |

**Os 7 dias contam da contratação ou do acesso**, e não se compram: cláusula que retira o arrependimento é nula, mesmo aceita pelo cliente.

A tensão real de curso gravado: o aluno pode consumir tudo em 7 dias e pedir reembolso. Isso é risco de negócio a mitigar por **liberação progressiva de módulo**, não por cláusula — cláusula que remove o direito não vale.

## O que precisa estar escrito

Marque o estado de cada um na sua operação (existe, não existe, a confirmar).

| Documento | O que precisa responder |
| --- | --- |
| **Termos de uso / contrato do curso** | o que se vende, prazo de acesso, o que acontece se a plataforma mudar, se há certificado, o que é proibido (compartilhar login, redistribuir aula) |
| **Política de reembolso** | os 7 dias do CDC + o que vale depois disso (a política própria, se houver) |
| **Política de privacidade** | ver `lgpd-privacy-policy` |
| **Política de cookies** | ver as skills de `cookie-consent-skills` |

Ordem de prioridade: termos e reembolso primeiro, porque são os que aparecem numa reclamação; cookie depois.

## Renovação, assinatura e cobrança recorrente

Se o modelo for ou virar assinatura:

- Aviso claro **antes** de cada renovação, com valor e data.
- Cancelamento pelo mesmo canal da compra, sem fricção deliberada.
- Reajuste comunicado com antecedência.
- Nunca mais barreiras para sair do que para entrar. Padrão escuro em cancelamento é o que mais gera autuação de Procon.

## Marco Civil da Internet (Lei 12.965/2014)

O que toca a operação:

| Ponto | Aplicação |
| --- | --- |
| Guarda de registro de acesso | aplicação de internet **deve** guardar log de acesso por 6 meses, sob sigilo |
| Responsabilidade por conteúdo de terceiro | comentário de terceiro no blog só gera responsabilidade após **ordem judicial** de remoção — mas notificação extrajudicial obriga a analisar |
| Neutralidade e sigilo | não inspecionar nem repassar conteúdo de comunicação de usuário |

Se o site tem comentário aberto, ter um canal de denúncia e um processo de análise vale mais que a discussão jurídica.

## ECA Digital (Lei 15.211/2025) — o serviço está no escopo?

Em vigor desde 17/03/2026 (Decreto 12.880/2026). O [guia orientativo da ANPD sobre fornecedores de TI](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-fornecedores-de-produtos-ou-servicos-de-tecnologia-da-informacao.pdf/@@display-file/file) (v1.0, out/2026; notícia da ANPD de 28/10/2026 · [notícia no Club Martech](https://clubmartech.com.br/noticias/anpd-guia-fornecedores-eca-digital/)) diz que a lei alcança produto ou serviço de TI direcionado a crianças e adolescentes ou de **acesso provável** por eles (probabilidade de uso + facilidade de acesso + significativo grau de risco). Para oito categorias o acesso provável é **presumido** e o teste é, em regra, desnecessário:

redes sociais · lojas de aplicações · sistemas operacionais · serviços com controle editorial · jogos eletrônicos · conteúdo adulto · **sistemas de geração de conteúdo e interação por instruções em linguagem natural** (IA generativa) · e-commerce que intermedeia produto ou serviço proibido a menores.

Como aplicar:

1. Antes de lançar produto, ferramenta ou chat, confira se ele cai numa das oito. Fora delas, rode o teste dos três requisitos (fluxograma no Anexo III do guia).
2. **Registre a análise** com data e evidência: o guia pede evidência documentada da eficácia das medidas. Público autodeclarado não vincula a ANPD; aferição de idade decorre do enquadramento, não o afasta.
3. Ferramenta web ou chat próprio que gera conteúdo a partir de texto do usuário pode estar na categoria de IA generativa — enquadramento é decisão com o jurídico, não desta skill.
4. Publicidade e design atrativos a crianças são indícios auxiliares no teste, não gatilho sozinhos: revise criativo e interface com isso em mente.
5. Pergunte às plataformas usadas (redes, e-commerce) como elas tratam o próprio enquadramento.

## Direito autoral no conteúdo (Lei 9.610/1998)

O que um blog ou curso publica todo dia esbarra nisto:

| Uso | Regra prática |
| --- | --- |
| **Citação** de livro ou relatório | permitida para estudo e crítica, **curta**, com autor e obra identificados. Não é permitido reproduzir capítulo |
| **Gráfico ou tabela** de relatório de terceiro | refaça com os dados e cite a fonte. Não recorte a imagem |
| **Dado de mercado** | número é fato, não obra — mas **cite a fonte e o ano**, que é regra editorial da casa de qualquer forma |
| **Imagem de banco** | licença arquivada. E licença de autor ≠ autorização da pessoa retratada (ver [`uso-de-imagem.md`](uso-de-imagem.md)) |
| **Trilha de áudio** | só trilha royalty-free ou licenciada, com a licença arquivada junto |
| **Conteúdo gerado por IA** | o risco de derivar de obra protegida não desaparece por ter passado pelo modelo. Não peça "no estilo de <autor vivo>" |
| **Material do curso** | é obra do negócio. Os termos precisam proibir redistribuição, e a proibição precisa estar escrita para valer |

Relatórios de mercado guardados no acervo são para **fundamentar**, não para reproduzir. O padrão editorial resolve: dado com fonte e ano, no texto, refeito na sua forma.

## Quando chamar advogado

- Redigir ou revisar termos, contrato e política de reembolso — **antes de publicar**.
- Notificação extrajudicial, reclamação de Procon, ou pedido de remoção de conteúdo.
- Modelo de cobrança recorrente, ou venda para pessoa jurídica com nota e contrato.
- Uso de obra de terceiro em que a resposta não é obviamente "sim, com citação".

Nesses casos o assistente organiza os fatos, monta a minuta se pedirem, e **diz que precisa de revisão jurídica antes de publicar**. Não estima risco nem afirma conformidade.
