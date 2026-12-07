# Core update — o protocolo de leitura

Referência da skill de visibilidade em busca. Abra quando o tráfego orgânico oscilar e houver core update anunciado, em implantação ou recém-concluído, ou quando alguém pedir "o que fazer com o update".

Fonte do método: [documentação do Google sobre core updates](https://developers.google.com/search/docs/appearance/core-updates) (última atualização da página: 10/12/2025) e [como se manter informado](https://developers.google.com/search/docs/ranking/stay-informed), da central de ranking do Search Central lançada em 24/11/2026. Casos que originaram esta referência: [core update de novembro](https://clubmartech.com.br/noticias/google-core-update-novembro/) (10 a 24/11/2026) e [pré-anúncio do de dezembro](https://clubmartech.com.br/noticias/google-core-update-dezembro-ranking-hub/) (24/11/2026).

## 1. Durante a implantação: não mexer

- Oscilação de posição enquanto o [Search Status Dashboard](https://status.search.google.com/) mostra o update em andamento pode ser da implantação, não do site. **Reescrita, corte de seção, troca de template, remoção em massa e migração ficam em espera** até a leitura completa.
- Apagar conteúdo é último recurso. "Quick fix" (tirar um elemento porque "ouviu dizer que faz mal") está fora.
- Saúde técnica continua valendo em qualquer semana: cobertura de indexação, erro de rastreamento, redirect quebrado e tag de medição ausente podem coincidir com o update e precisam ser descartados primeiro.
- Com pré-anúncio (o de dezembro de 2026 foi o primeiro), evite mudança grande no site na semana provável de início: ela embaralha a causa.

## 2. As datas: anotar antes de analisar

1. Registre no dashboard de tráfego orgânico (e no painel de BI que a equipe usa) a data do pré-anúncio, do início e do fim registrados no painel de status, com hora e fuso. Sem isso, a variação é atribuída a campanha ou mudança de site.
2. Registre também as mudanças do site e as campanhas do período, para separar causas.
3. Confira se o painel mostra o incidente como "ativo" sem ter começado (aconteceu no pré-anúncio de dezembro): leia o texto e a data do incidente antes de atribuir qualquer queda ou alta.

## 3. A janela de comparação

- **Espere pelo menos uma semana completa depois do fim registrado** no painel antes de analisar no Search Console.
- Compare **essa semana seguinte à espera** com **uma semana anterior ao início** da implantação. Separe a semana-base já no início do update.
- Exemplo do update de novembro de 2026: início 10/11, fim 24/11 → semana 25/11–1º/12 fora da análise; comparar 2–8/12 com uma semana anterior a 10/11.
- Se o próximo update começar antes do fim da espera, a leitura do anterior fica contaminada: declare isso no relatório em vez de forçar a conclusão.
- Dados de 9 a 11/11/2026 do relatório de IA generativa do Search Console têm erro de registro já noticiado: não use esse intervalo como base sem conferir.

## 4. O corte

1. **Por tipo de busca, separadamente:** Web, Google Imagens, modo Vídeo e aba Notícias. A queda pode estar em um só.
2. **Por página e consulta principais:** classifique cada perda.
   - **Pequena** (exemplo do Google: posição 2 → 4): sem ação drástica; evite mexer em conteúdo que já performa.
   - **Grande** (exemplo do Google: 4 → 29): avaliação profunda com as perguntas de autoavaliação do Google, no site inteiro e nas páginas mais afetadas.
3. **Concentrada ou espalhada?** Perda concentrada em poucas URLs aponta para página; espalhada aponta para o site ou para o tipo de conteúdo.

## 5. Depois da leitura

- Melhoria pode aparecer em dias ou meses, às vezes só no próximo core update; não há garantia de efeito visível. Não prometa recuperação com prazo.
- Feedback ao Google: dono verificado pode enviar pelo Search Console identificando o update com a hashtag do painel (exemplo da página: `#NovemberCoreUpdate2026`), com recorte do relatório de desempenho, consultas, idioma, URLs de exemplo e impacto. Não gera ajuste manual de URL.
- Assine os avisos com feed: painel de status, blog do Search Central e changelog da documentação.

## Entregável

Tabela: tipo de busca · página/consulta · posição antes × depois · pequena ou grande · causa técnica descartada? · ação (nenhuma / avaliação profunda) · data da próxima releitura. Termine com as datas usadas e o que ficou de fora da janela.
