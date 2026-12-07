"""E-mails de marketing: conversão (três níveis) e a biblioteca por etapa do funil, produto e campanha.

Cada modelo declara FUNIL, ESTRUTURA (AIDA, PAS, BAB, 4Ps, FAB, curadoria…), o MAPA estrutura → bloco e os GATILHOS do
Sexy Canvas (André Diamand: 7 pecados · vaidade, preguiça, ganância, luxúria, gula, inveja, ira; 7 elementos da criança ·
amor, diversão, liberdade, curiosidade, pertencimento, recompensa, segurança). Gatilho é lente de copy, não truque:
nada de urgência ou escassez inventada. Prazo, preço, vaga, bônus e garantia só com valor real, por isso
entram como variável. Conteúdo citado (artigos, verbete, notícia, ferramenta) é do site da marca de exemplo, lido em 2026-10-04."""
from molde import *

CAMP = "[CAMPANHA]"   # a ação, igual em todos os canais, gerada pelo seu padrão de UTM
# Citação na peça: só frase real e verificada, com fonte. Preencha antes de usar.
CITACAO = ("[CITAÇÃO REAL E VERIFICADA DE QUEM ASSINA]", FUNDADOR["nome"], "[FONTE DA CITAÇÃO]")

def L(caminho, conteudo, midia="promocional", campanha=CAMP):
    return url(caminho, midia, campanha, conteudo)

def gap(h=24):
    return f'<div style="height:{h}px; line-height:{h}px; font-size:1px;">&nbsp;</div>'

VAR_MKT = "[PRIMEIRO_NOME] (com fallback) · [CAMPANHA] (padrão de UTM) · [LINK_PREFERENCIAS] (central de preferências da plataforma, que inclui o descadastro)"

def mkt(nome, *, grupo, funil, estrutura, mapa, gatilhos, descricao, assunto, preheader, linhas, variaveis="", moldura=False,
        midia="promocional", campanha=CAMP, rodape_estilo="claro", promocao=False):
    linhas = linhas + [rodape(MOTIVO_MARKETING, True, L("/", "rodape", midia, campanha), rodape_estilo)]
    montar(nome, assunto=assunto, preheader=preheader, linhas=linhas, grupo=grupo, tipo=f"marketing · {grupo.lower()}",
           funil=funil, estrutura=estrutura, mapa=mapa, gatilhos=gatilhos, descricao=descricao, moldura=moldura,
           variaveis=(variaveis + " · " if variaveis else "") + VAR_MKT, promocao=promocao)

def assin(midia="promocional", campanha=CAMP, **kw):
    return assinatura(link_site=L("/", "assinatura", midia, campanha), **kw)

# ===================================================================================== conversão · três níveis
def conversao():
    comum = dict(grupo="Fundo · conversão", funil="Fundo · primeiro envio de conversão (até 90 palavras no direto e no padrão)",
                 estrutura="PAS (problema, agitação, solução)", gatilhos="Curiosidade · Vaidade (reconhece quem já executa) · Segurança",
                 assunto="O sistema que você opera, mas ninguém te mostrou",
                 preheader="Marketing e tecnologia conectados, com o mapa inteiro e os precipícios marcados.",
                 variaveis="[LINK_CTA] (página da formação, com UTM)")
    mkt("modelo-email-conversao-direto.html", **comum, descricao="Carta curta de quem assina, um link no texto. A versão que mais parece e-mail de pessoa.",
        mapa="P: o sistema que ninguém explicou · A: relatório que não fecha · S: a formação e o critério · link",
        linhas=[topo("carta"), secao(
            p("Oi, [PRIMEIRO_NOME].", mb=20) +
            p("Você já sabe operar a ferramenta. O que quase ninguém explica é o sistema inteiro: por que o relatório não fecha com a campanha, onde o dado se perde entre o formulário e o CRM.") +
            p("A formação Club Martech conecta + de 15 disciplinas de marketing e tecnologia nesse mapa. Não adianta aprender mais um botão se falta critério para escolher qual apertar.", mb=20) +
            p(seta("Ver como a formação está organizada", "[LINK_CTA]", tam=16), mb=28) + assin(despedida="Abraço,"),
            pad="0 40px 40px 40px")])
    mkt("modelo-email-conversao.html", **comum, descricao="Cabeçalho claro, título no corpo, um botão e assinatura com foto.", promocao=True,
        mapa="rótulo + título (P) · parágrafo 1 (A) · parágrafo 2 com destaque (S) · botão",
        linhas=[topo("claro"), secao(
            rotulo("Formação Club Martech") + h1("O mapa do sistema que você já opera") + lead("De executor de ferramenta a operador de sistema.", mb=24) +
            p("[PRIMEIRO_NOME], você já sabe operar a ferramenta. O que ninguém explicou foi o sistema inteiro: por que o relatório não fecha com a campanha, onde o dado se perde entre o formulário e o CRM.") +
            p("A formação conecta + de 15 disciplinas nesse mapa. " + destaque("Não adianta aprender mais um botão se falta critério para escolher qual apertar."), mb=28) +
            botao("Ver como a formação está organizada", "[LINK_CTA]"), pad="40px 40px 40px 40px"),
            secao(assin(despedida="Abraço,"), pad="0 40px 40px 40px")])
    mkt("modelo-email-conversao-elaborado.html", **{**comum, "funil": "Fundo · novo argumento (passa de 90 palavras: não use no primeiro envio)"},
        descricao="Moldura, degradê, faixa antes e depois, grade das disciplinas e citação verificada.", moldura=True, rodape_estilo="escuro",
        mapa="destaque (P) · antes × depois (A) · grade das disciplinas + citação (S) · botão",
        linhas=[topo("faixa"),
                secao(pilula("Formação Club Martech", escuro=True) + gap(20) + h1("O mapa do sistema que você já opera", cor=W, tam=38) +
                      p("De executor de ferramenta a operador de sistema.", cor=W, tam=18, mb=0), fundo="v", pad="56px 40px 52px 40px"),
                secao(p("[PRIMEIRO_NOME], você já sabe operar a ferramenta. O que ninguém explicou foi o sistema inteiro: por que o relatório não fecha com a campanha, onde o dado se perde entre o formulário e o CRM, por que trocar de plataforma não resolveu.", mb=0), pad="40px 40px 32px 40px"),
                secao(rotulo("A virada") + h2("De quem opera a tela a quem desenha o sistema", mb=24) +
                      antes_depois("Executor de ferramenta", ["Opera a plataforma, mas não explica por que o número não fecha", "Troca de ferramenta quando algo quebra", "Decide pelo hábito ou pela tendência"],
                                   "Operador de sistema", ["Enxerga onde o dado se perde entre o formulário e o CRM", "Escolhe a ferramenta pelo critério", "Defende a decisão com argumento"]),
                      pad="8px 40px 40px 40px"),
                secao(rotulo("O que a formação conecta", cor=VC) + h2("As disciplinas da formação, num mapa só", cor=W, mb=24) + grade_modulos(), fundo="k", pad="40px 36px 40px 36px"),
                secao(citacao(*CITACAO), pad="40px 40px 32px 40px"),
                secao(botao("Ver como a formação está organizada", "[LINK_CTA]"), pad="0 40px 40px 40px"), fio(),
                secao(assin(despedida="Abraço,"), pad="32px 40px 40px 40px")])

# ===================================================================================== topo de funil
def topo_newsletter():
    """Novidades da semana: newsletter de notícias, na ordem da skill `newsletter` (abertura, "na edição
    de hoje", destaque, notícias, conclusão que o leitor repetiria, chamada de resposta). Conteúdo real: as seis notícias
    publicadas em /noticias de 3 a 5/12/2026; imagens em JPG de 300×200 (o Outlook não mostra WebP)."""
    m = "newsletter"
    IMG = UP + "2026/12/email-noticia-{}.jpg"
    N = [  # (imagem, tema, data, título, resumo, slug)
        ("pmax", "Mídia paga", "05/12", "Performance Max liga a extração de imagens por padrão desde 4 de dezembro",
         "Vale para campanhas novas, mesmo com a chave da conta desligada. Quem recusou a extração precisa conferir o ativo antes de publicar.",
         "google-pmax-extracao-imagens-padrao"),
        ("exata", "Mídia paga", "05/12", "Google Ads: correspondência exata e de frase passam a ser elegíveis em AI Overviews e AI Mode",
         "Só para consultas de compra direta. A página de ajuda lista o inglês e não cita o Brasil entre os mercados.",
         "google-ads-exata-frase-ai-overviews-ai-mode"),
        ("sfagentes", "Agentes de IA", "05/12", "Salesforce dá cota mensal de ações a agentes pessoais e mede os empresariais em Flex Credits",
         "Ainda sem cobrança: a empresa diz que não mede nem cobra o uso de agentes de terceiros, como Claude, Copilot e ChatGPT.",
         "salesforce-agentes-cota-agent-actions-flex-credits"),
        ("sfresultado", "Mercado e negócios", "05/12", "Salesforce reporta receita de US$ 11,6 bilhões no 3º trimestre fiscal, alta de 13%",
         "A projeção do ano subiu US$ 75 milhões; o fluxo de caixa livre caiu 33%.",
         "salesforce-resultado-3t-fy27"),
        ("ergo", "Inteligência Artificial", "04/12", "Amazon lança o Ergo, modelo de pesos abertos com 1,1 trilhão de parâmetros",
         "Está no Bedrock, a partir de US$ 1 por milhão de tokens de entrada, e os pesos podem ser baixados no Hugging Face.",
         "amazon-ergo-modelo-aberto-1-1-trilhao"),
        ("nsa", "Inteligência Artificial", "03/12", "NSA pede migração imediata para a criptografia pós-quântica após descobertas de IA de fronteira",
         "O governo diz que não há ameaça imediata e não nomeia empresas nem algoritmos.",
         "nsa-ia-criptografia-pos-quantica")]

    def foto_noticia(img, titulo, slug, larg):
        alt = titulo.replace('"', "&quot;")
        return (f'<a href="{L("/noticias/" + slug + "/", "imagem", m)}" target="_blank"><img class="img-m" src="{IMG.format(img)}" width="{larg}" '
                f'height="{round(larg * 2 / 3)}" alt="{alt}" style="display:block; width:{larg}px; height:auto; border-radius:12px;"></a>')

    def texto_noticia(tema, data, titulo, resumo, slug, tam_h=17):
        href = L("/noticias/" + slug + "/", "link-texto", m)
        return (f'<p style="margin:0 0 8px 0;">{pilula(tema)}</p>' + rotulo("Notícia · " + data, cor=VE, mb=4) +
                h3(titulo, mb=6, tam=tam_h, href=L("/noticias/" + slug + "/", "titulo", m)) + T("p", resumo, tam=15, lh=1.55, mb=10) + seta("Ler a notícia", href))

    d = N[0]
    destaque_ = colunas([foto_noticia(d[0], d[3], d[5], 220),
                         texto_noticia(d[1], d[2], d[3], d[4], d[5], tam_h=20)], gap=24, larguras=["220", "100%"])
    resto = "".join(
        f'<div class="bd" style="border-top:1px solid {BD}; padding:24px 0;">' +
        colunas([foto_noticia(i[0], i[3], i[5], 160), texto_noticia(i[1], i[2], i[3], i[4], i[5])], gap=20, larguras=["160", "100%"]) + '</div>'
        for i in N[1:])
    hoje = lista_icones([
        "<strong>Performance Max</strong> liga a extração de imagens por padrão desde 4/12",
        "<strong>Google Ads:</strong> exata e de frase entram em AI Overviews e AI Mode",
        "<strong>Salesforce:</strong> US$ 11,6 bi de receita e agentes medidos em Flex Credits",
        "<strong>Amazon Ergo:</strong> 1,1 trilhão de parâmetros e pesos abertos",
        "<strong>NSA</strong> pede migração pós-quântica imediata"], glifo=GLIFO["seta"], tam=22, mb=10, fonte_txt=15)
    byline = linha_icone(foto(40, anel=False), T("p", forte(FUNDADOR["nome"]), tam=14, lh=1.3, mb=0) + T("p", "Edição [NUMERO_DA_EDICAO]", tam=13, lh=1.3, cor=VE, mb=0), gap=12, valign="middle")
    abertura = p("[PRIMEIRO_NOME], esta semana o Google mexeu no que vem ligado por padrão nos anúncios, a Salesforce passou a medir agentes por cota e a Amazon abriu um modelo de 1,1 trilhão de parâmetros. Seis notícias, o que mudou e o que conferir.", mb=0)
    conclusao = (rotulo("A frase da semana") +
                 h2("Plataformas mudam o padrão antes de você pedir", tam=22, mb=10) +
                 p("O Google ligou a extração de imagens, abriu a correspondência exata e de frase às respostas de IA e a Salesforce começou a medir agentes por cota. Antes de culpar o resultado, confira o que mudou na sua conta sem você pedir.", mb=12) +
                 p("Abra a conta de anúncios, veja o que veio ligado por padrão e <strong>responda este e-mail</strong> com o que encontrar.", mb=0))
    mkt("email-topo-newsletter.html", grupo="Topo · newsletter", funil="Topo · relacionamento recorrente com a base",
        estrutura="Curadoria de notícias (na edição de hoje · destaque · cinco notícias · conclusão)",
        mapa="byline e abertura · na edição de hoje · destaque com imagem · notícias com tema e data · conclusão · despedida",
        gatilhos="Curiosidade · Pertencimento (a mesma leitura da comunidade) · Preguiça (a seleção vem pronta)",
        descricao="Newsletter das novidades da semana, com as notícias reais do site: assunto A (factual) e B (provocativa), lista \"na edição de hoje\", destaque com imagem, cinco notícias, conclusão e chamada para responder. Assunto B: \"O que o Google e a Salesforce mudaram sem você pedir\".",
        assunto="Performance Max liga a extração de imagens por padrão", preheader="Seis notícias da semana: Google Ads, Salesforce, Amazon e NSA, com o que muda para você.",
        midia=m, variaveis="[DATA_DA_EDICAO] [NUMERO_DA_EDICAO] · campanha da série no padrão newsletter-aaaa-mm-dd",
        linhas=[topo("claro", "Novidades da semana · [DATA_DA_EDICAO]"),
                secao(byline + gap(20) + abertura, pad="8px 40px 24px 40px"),
                secao(rotulo("Na edição de hoje") + hoje, pad="0 40px 24px 40px"),
                secao(cartao(destaque_, pad="24px"), pad="0 40px 16px 40px"),
                secao(resto, pad="0 40px 8px 40px"),
                secao(cartao(conclusao, pad="24px"), pad="16px 40px 32px 40px"), fio(),
                secao(assin(m, despedida="Até a próxima edição,"), pad="32px 40px 40px 40px")])

def topo_boas_vindas():
    m, camp = "automacao", "perene-boas-vindas"
    def porta(glifo, titulo, texto, caminho, acao):
        return cartao(icone(glifo, V) + gap(16) + h3(titulo) + T("p", texto, tam=15, lh=1.55, mb=14) + seta(acao, L(caminho, "link-texto", m, camp)), pad="24px")
    grade = (colunas([porta(GLIFO["artigo"], "Blog", "Artigos sobre o sistema por trás do marketing, do dado à decisão.", "/blog/", "Ler o blog"),
                      porta(GLIFO["glossario"], "Glossário", "Termos de martech explicados com contexto, não com definição de dicionário.", "/glossario/", "Abrir o glossário")]) +
             gap(16) +
             colunas([porta(GLIFO["ferramenta"], "Ferramentas", "Ferramentas web gratuitas para o trabalho do dia a dia.", "/tools/", "Ver as ferramentas"),
                      porta(GLIFO["noticia"], "Notícias", "O que mudou no mercado e o que isso muda na sua operação.", "/noticias/", "Ler as notícias")]))
    canal = cartao(rotulo("Comunidade", cor=VC) + h3("Prefere acompanhar pelo WhatsApp?", cor=W) +
                   T("p", "O canal do Club Martech avisa quando sai coisa nova no site.", tam=15, lh=1.55, cor=W, mb=20) +
                   botao("Entrar no canal", REDES[3][1], "branco", cheio_m=False), fundo="k", pad="28px")
    mkt("email-topo-boas-vindas.html", grupo="Topo · boas-vindas", funil="Topo · primeiro e-mail depois do cadastro (régua automática)",
        estrutura="Mapa de boas-vindas (o que existe, por onde começar, próximo passo)", mapa="destaque de boas-vindas · quatro portas do site · comunidade · menção leve à formação",
        gatilhos="Pertencimento · Liberdade (escolha por onde entrar) · Recompensa (o que já está aberto e é gratuito)",
        descricao="Grade 2 × 2 com ícones, cartão preto da comunidade e menção leve à formação. Moldura com faixa preta.",
        assunto="Boas-vindas ao Club Martech", preheader="O que já está aberto no site e por onde começar.", midia=m, campanha=camp, moldura=True,
        linhas=[topo("faixa"),
                secao(pilula("Boas-vindas", escuro=True) + gap(20) + h1("Que bom ter você por aqui, [PRIMEIRO_NOME]", cor=W, tam=34) +
                      p("A partir de agora você recebe o que a gente publica sobre marketing, tecnologia e dados. Antes, um mapa do que já está aberto no site.", cor=W, tam=17, mb=0),
                      fundo="v", pad="52px 40px 48px 40px"),
                secao(rotulo("Por onde começar") + h2("Quatro portas abertas", mb=24) + grade, pad="40px 40px 32px 40px"),
                secao(canal, pad="0 40px 32px 40px"),
                secao(p("Uma última coisa: o Club Martech também tem uma formação, para quem quer entender o sistema inteiro. Quando fizer sentido, ela está " + link("aqui", "[LINK_CTA]") + ".", mb=0),
                      pad="0 40px 32px 40px"), fio(),
                secao(assin(m, camp, despedida="Abraço,"), pad="32px 40px 40px 40px")],
        variaveis="[LINK_CTA] (formação)")

def topo_diagnostico():
    caixa = cartao(h3("Se você se viu em dois deles, o que falta não é mais uma ferramenta.", cor=W, tam=19, mb=10) +
                   T("p", "É entender como marketing, dados e tecnologia se conectam. É isso que a formação Club Martech organiza em + de 15 disciplinas.", tam=15, lh=1.6, cor=W, mb=24) +
                   botao("Ver o mapa da formação", "[LINK_CTA]"), fundo="k", pad="32px")
    mkt("email-topo-diagnostico.html", grupo="Topo · diagnóstico", funil="Topo para meio · nutrição de quem baixou material ou lê o blog",
        estrutura="PAS em lista numerada (problema nomeado em três sinais, agitação na consequência, solução no fechamento)",
        mapa="título-pergunta · três sinais numerados (P e A) · caixa preta com a saída (S) · botão",
        gatilhos="Curiosidade (será que sou eu?) · Vaidade (quem já executa se reconhece) · Segurança (nomear o problema alivia)",
        descricao="Lista com o número de passo do design system (fino e grande) e caixa preta de fechamento.",
        assunto="Três sinais de que você bateu no teto", preheader="Se dois deles parecem familiares, o problema não é a ferramenta.",
        linhas=[topo("claro"),
                secao(rotulo("Diagnóstico") + h1("Três sinais de que você bateu no teto") + p("[PRIMEIRO_NOME], quem já executa marketing costuma reconhecer pelo menos um destes.", mb=8) +
                      numerados([("O relatório não fecha com a campanha", "E ninguém sabe dizer em que ponto o número se perde."),
                                 ("Trocar de ferramenta não resolveu", "O mesmo problema voltou na plataforma nova."),
                                 ("Você executa, mas não decide", "A decisão chega pronta, e o porquê fica com outra pessoa.")]), pad="40px 40px 32px 40px"),
                secao(caixa, pad="0 40px 40px 40px"),
                secao(assin(despedida="Abraço,"), pad="0 40px 40px 40px")],
        variaveis="[LINK_CTA] (formação)")

def topo_conteudo_tema():
    m = "newsletter"
    menta = mod(2)[1]
    faixa = f'<div style="height:6px; line-height:6px; font-size:1px; background-color:{menta}; border-radius:6px; width:64px;">&nbsp;</div>'
    texto = (T("p", "Aprenda a usar a notação BPMN em marketing operations: mapear fluxos de trabalho, organizar as passagens entre equipes e só então automatizar.", tam=16, lh=1.6, mb=16) +
             lista_icones(["Como mapear um fluxo de trabalho com a notação", "Onde ficam as passagens entre equipes, e por que o retrabalho mora nelas", "Quando a automação entra: depois do processo desenhado"],
                          cor=menta, tam=22, mb=10, fonte_txt=15))
    mkt("email-topo-conteudo-tema.html", grupo="Topo · conteúdo por tema", funil="Topo · distribuição de um artigo para a base",
        estrutura="AIDA (atenção na faixa e no título, interesse no resumo, desejo no que o leitor leva, ação no botão)",
        mapa="faixa e pílula do tema + título (A) · resumo (I) · lista do que o artigo entrega (D) · botão na cor do tema (A)",
        gatilhos="Curiosidade · Preguiça (o atalho para não refazer trabalho) · Recompensa (leitura gratuita)",
        descricao="E-mail tematizado pela cor do módulo (Operações de Marketing, menta): faixa, pílula, marcadores e contorno do botão na cor do tema.",
        assunto="BPMN: o mapa que tira o retrabalho da equipe", preheader="Fluxos, passagens entre equipes e automação com a notação BPMN.", midia=m,
        linhas=[topo("claro"),
                secao(faixa + gap(24) + f'<p style="margin:0 0 16px 0;">{pilula_tema("Operações de Marketing", menta)}</p>' +
                      h1("BPMN para marketing operations") + lead("Como mapear processos e eliminar retrabalho na equipe.", mb=28) +
                      colunas([texto, f'<a href="{L("/blog/bpmn/", "imagem", m)}" target="_blank"><img class="img-m" src="{UP}2026/08/bpmn-300x200.png" width="200" height="133" alt="BPMN para marketing operations" style="display:block; width:200px; height:auto; border-radius:12px; border:0;"></a>'],
                              gap=24, larguras=["100%", "200"]), pad="40px 40px 32px 40px"),
                secao(botao("Ler o artigo completo", L("/blog/bpmn/", "botao-principal", m), "escuro", cor=menta), pad="0 40px 40px 40px"), fio(),
                secao(assin(m, despedida="Boa leitura,"), pad="32px 40px 40px 40px")])

# ===================================================================================== meio de funil
def meio_convite_aula():
    inscr = "[LINK_INSCRICAO]"
    quem = cartao(rotulo("Quem conduz", cor=VE) + assinatura(None, link_site=L("/", "assinatura"), tam=72, cargo=FUNDADOR["cargo"]), pad="24px")
    mkt("email-meio-convite-aula.html", grupo="Meio · convite para aula", funil="Meio · convite #1 para aula ao vivo (evento)",
        estrutura="AIDA de evento (data no primeiro bloco, percurso, quem conduz, CTA duas vezes)",
        mapa="destaque com título e promessa (A) · data e local (I) · percurso em três tópicos (D) · quem conduz · botão e link (A)",
        gatilhos="Curiosidade · Pertencimento (aula ao vivo com a turma) · Recompensa (o que se leva da aula)",
        descricao="Convite com bloco de data, percurso numerado e cartão de quem conduz, com foto.",
        assunto="Aula ao vivo: [TEMA_DA_AULA]", preheader="[DATA_BR], às [HORARIO_BR]. O que você leva da aula está aqui dentro.", moldura=True,
        variaveis="[TEMA_DA_AULA] [TITULO_DA_AULA] [PROMESSA_DA_AULA] [DATA_BR] [DIA] [MES] [HORARIO_BR] [PLATAFORMA] [GRATUITA_OU_VALOR] [TOPICO_1..3] [DETALHE_1..3] [LINK_INSCRICAO] (com UTM)",
        linhas=[topo("faixa"),
                secao(pilula("Aula ao vivo", escuro=True) + gap(20) + h1("[TITULO_DA_AULA]", cor=W, tam=36) + p("[PROMESSA_DA_AULA]", cor=W, tam=17, mb=0), fundo="v", pad="52px 40px 48px 40px"),
                secao(data_bloco("[MES]", "[DIA]", [("Quando", "[DATA_BR], às [HORARIO_BR]"), ("Onde", "Online, no [PLATAFORMA]"), ("Inscrição", "[GRATUITA_OU_VALOR]")]) + gap(28) +
                      botao("Garantir minha vaga", inscr), pad="40px 40px 40px 40px"), fio(),
                secao(rotulo("O que você vai ver") + h2("O percurso da aula", mb=8) +
                      numerados([("[TOPICO_1]", "[DETALHE_1]"), ("[TOPICO_2]", "[DETALHE_2]"), ("[TOPICO_3]", "[DETALHE_3]")]), pad="32px 40px 32px 40px"),
                secao(quem, pad="0 40px 32px 40px"),
                secao(p("Ficou com vontade de ir? " + link("Garantir minha vaga", inscr) + ".", mb=0), pad="0 40px 40px 40px")])

def meio_comparativo():
    mkt("email-meio-comparativo.html", grupo="Meio · comparativo", funil="Meio · novo argumento para quem abriu e não clicou",
        estrutura="BAB (before, after, bridge: antes, depois e a ponte)", mapa="título · antes (executor) · depois (operador) · a ponte (formação) · botão",
        gatilhos="Vaidade (o profissional que você quer ser) · Liberdade (escolher a ferramenta pelo critério) · Segurança (defender a decisão)",
        descricao="Dois cartões lado a lado, vazado e violeta, que empilham no celular.",
        assunto="Executor de ferramenta ou operador de sistema?", preheader="A diferença não está no que você sabe operar.",
        linhas=[topo("claro"),
                secao(rotulo("Antes e depois") + h1("A diferença não está no que você sabe operar") +
                      p("[PRIMEIRO_NOME], dois profissionais podem dominar as mesmas ferramentas e entregar resultados muito diferentes. O que separa os dois é critério.", mb=0), pad="40px 40px 32px 40px"),
                secao(antes_depois("Antes", ["Opera a plataforma e não explica por que o número não fecha", "Troca de ferramenta quando algo quebra", "Decide pelo hábito"],
                                   "Depois", ["Enxerga onde o dado se perde no caminho", "Escolhe a ferramenta pelo critério", "Defende a decisão com argumento"]), pad="0 40px 32px 40px"),
                secao(rotulo("A ponte") + h2("Como se atravessa") +
                      p("A formação Club Martech conecta + de 15 disciplinas de marketing e tecnologia: primeiro o porquê de cada peça, depois como elas se ligam.", mb=24) +
                      botao("Ver como a formação está organizada", "[LINK_CTA]"), pad="8px 40px 40px 40px"),
                secao(assin(despedida="Abraço,"), pad="0 40px 40px 40px")],
        variaveis="[LINK_CTA] (formação)")

def meio_objecoes():
    def qa(pergunta, resposta):
        return linha_icone(icone(GLIFO["pergunta"], V, 32, raio=16, fonte=15), h3(pergunta, mb=6) + T("p", resposta, tam=15, lh=1.6, mb=0), gap=16)
    pares = [("É um curso de ferramenta?", "Não. A formação explica o sistema por trás das ferramentas: por que cada peça existe e como as + de 15 disciplinas se conectam. A ferramenta muda; o critério para escolher fica."),
             ("Serve para quem está começando no marketing?", "Ela foi pensada para quem já executa e bateu num teto que a ferramenta não resolve. Se você está no começo, o " + link("blog", L("/blog/", "link-texto")) + " e o " + link("glossário", L("/glossario/", "link-texto")) + " são um ponto de partida melhor."),
             ("Como é a formação por dentro?", "São + de 15 módulos, dos fundamentos de martech a dados, CRM, SEO, privacidade e IA."),
             ("Quanto custa e como funciona o acesso?", "[PRECO_E_CONDICOES]. O acesso fica na área do aluno, em [PLATAFORMA_DE_ACESSO].")]
    corpo = "".join(f'<div class="bd" style="{"border-top:1px solid " + BD + ";" if i else ""} padding:24px 0;">{qa(q, a)}</div>' for i, (q, a) in enumerate(pares))
    mkt("email-meio-objecoes.html", grupo="Meio · objeções", funil="Meio · quem visitou a página da formação e não se inscreveu",
        estrutura="Objeção → resposta (perguntas reais, respostas curtas, sem rodeio)", mapa="título · quatro perguntas com ícone · botão",
        gatilhos="Segurança (tirar a dúvida que trava) · Preguiça (decidir sem pesquisar) · Pertencimento (para quem é e para quem não é)",
        descricao="Lista de perguntas e respostas com ícone de pergunta. Preço e acesso ficam em variável até o doc da formação ter valor.",
        assunto="As perguntas que eu mais ouço sobre a formação", preheader="Curso de ferramenta? Serve para quem está começando? Respondo aqui.",
        linhas=[topo("claro"),
                secao(rotulo("Perguntas e respostas") + h1("Antes de decidir, as perguntas que eu mais ouço") +
                      p("[PRIMEIRO_NOME], se alguma destas está na sua cabeça, a resposta vem curta.", mb=8) + corpo, pad="40px 40px 24px 40px"),
                secao(botao("Ver a formação por dentro", "[LINK_CTA]"), pad="0 40px 40px 40px"),
                secao(assin(despedida="Abraço,"), pad="0 40px 40px 40px")],
        variaveis="[LINK_CTA] [PRECO_E_CONDICOES] [PLATAFORMA_DE_ACESSO] (pendentes no doc da formação)")

def meio_manifesto():
    mkt("email-meio-manifesto.html", grupo="Meio · manifesto", moldura=True, funil="Meio · posicionamento para a base morna",
        estrutura="Manifesto pela negação da marca (para quem não é, para quem é, a crença, o convite)",
        mapa="frase-manifesto em fundo preto · não é pra você que · é pra você que · citação · botão",
        gatilhos="Pertencimento (o grupo de quem pensa assim) · Ira (contra o tutorial de botão) · Vaidade (é pra quem já executa)",
        descricao="Abertura tipográfica grande em preto, duas listas com ícone e a citação verificada de quem assina.",
        assunto="O Club Martech não é pra todo mundo", preheader="E isso é de propósito.",
        linhas=[topo("faixa"),
                secao(rotulo("Manifesto", cor=VC, mb=20) + h1("O Club Martech não é pra você que quer mais um tutorial de botão.", cor=W, tam=40, mb=0, xl=True), fundo="k", pad="16px 40px 56px 40px"),
                secao(h2("Não é pra você que", mb=16) +
                      lista_icones(["procura o passo a passo de uma ferramenta específica;", "quer uma fórmula pronta de campanha;", "espera resultado sem entender o porquê."], glifo=GLIFO["x"], cor=VE) +
                      gap(16) + h2("É pra você que", mb=16) +
                      lista_icones(["já executa e bateu num teto que a ferramenta não resolve;", "quer entender onde marketing, dados e tecnologia se conectam;", "precisa defender a decisão com argumento, não com hábito."]),
                      pad="48px 40px 24px 40px"),
                secao(citacao(*CITACAO), pad="16px 40px 32px 40px"),
                secao(botao("Ver se a formação é pra você", "[LINK_CTA]"), pad="0 40px 40px 40px"),
                secao(assin(despedida="Abraço,"), pad="0 40px 40px 40px")],
        variaveis="[LINK_CTA] (formação)")

# ===================================================================================== fundo de funil
def fundo_oferta():
    preco = cartao(rotulo("Investimento", cor=VE, mb=8) + T("p", "[PRECO]", tam=40, peso=700, lh=1.1, mb=6, extra="letter-spacing:-1px;") +
                   T("p", "[PARCELAMENTO]", tam=15, lh=1.5, mb=16) +
                   linha_icone(icone(GLIFO["check"], V, 24, raio=12, fonte=12), T("p", forte("Garantia: ") + "[GARANTIA]", tam=14, lh=1.5, mb=0), gap=10, valign="middle"),
                   pad="28px", borda=V, largura_borda=2)
    mkt("email-fundo-oferta.html", grupo="Fundo · oferta", funil="Fundo · oferta para quem já conhece a formação",
        estrutura="AIDA completo (atenção no destaque, interesse no problema, desejo no que está incluído e no preço, ação no botão)",
        mapa="destaque com a condição (A) · parágrafo do problema (I) · lista do que está incluído + cartão de preço e garantia (D) · botão (A)",
        gatilhos="Ganância (o que entra pelo investimento) · Recompensa (bônus reais) · Segurança (garantia e condições claras)",
        descricao="Oferta com lista do que está incluído e cartão de preço com contorno violeta. Tudo que é comercial fica em variável.",
        assunto="A formação Club Martech, com [CONDICAO_DA_OFERTA]", preheader="O que está incluído, quanto custa e como entrar.", promocao=True,
        variaveis="[CONDICAO_DA_OFERTA] [PRECO] [PARCELAMENTO] [GARANTIA] [ACESSO_E_PRAZO] [CERTIFICADO] [BONUS_1] [BONUS_2] [LINK_CTA]: só com valor real",
        linhas=[topo("claro"),
                secao(pilula("Formação Club Martech", escuro=True) + gap(20) + h1("Entenda o sistema inteiro, não só a próxima ferramenta", cor=W, tam=34) +
                      p("[CONDICAO_DA_OFERTA_EM_UMA_FRASE]", cor=W, tam=17, mb=0), fundo="v", pad="48px 40px 44px 40px", raio=20),
                secao(p("[PRIMEIRO_NOME], quem opera marketing sem enxergar o sistema passa o mês apagando incêndio: o relatório que não fecha, a integração que quebrou, a ferramenta nova que prometia resolver.", mb=0), pad="40px 40px 32px 40px"),
                secao(rotulo("O que está incluído") + h2("Tudo o que entra na sua inscrição", mb=20) +
                      lista_icones(["+ de 15 módulos, dos fundamentos de martech a IA", "[ACESSO_E_PRAZO]", "[CERTIFICADO]", "[BONUS_1]", "[BONUS_2]"]), pad="0 40px 24px 40px"),
                secao(preco, pad="0 40px 32px 40px"),
                secao(botao("Quero entrar na formação", "[LINK_CTA]"), pad="0 40px 40px 40px"),
                secao(assin(despedida="Abraço,"), pad="0 40px 40px 40px")])

def fundo_abertura():
    mkt("email-fundo-abertura-turma.html", grupo="Fundo · lançamento", funil="Fundo · abertura das inscrições (lançamento do produto)",
        estrutura="4Ps (promessa, imagem, prova, proposta)", mapa="destaque com a promessa · parágrafo que pinta o depois (imagem) · números e citação (prova) · botão e prazo real (proposta)",
        gatilhos="Curiosidade · Vaidade (o profissional que decide) · Pertencimento (a turma) · Segurança (prova estrutural, sem depoimento inventado)",
        descricao="Lançamento com prova em números grandes (+ de 15 módulos, 5 áreas, 1 mapa) e a citação verificada.",
        assunto="As inscrições da formação estão abertas", preheader="Inscrições abertas até [DATA_REAL_DE_ENCERRAMENTO].", moldura=True, rodape_estilo="escuro",
        variaveis="[DATA_REAL_DE_ENCERRAMENTO] (só com data real) · [LINK_CTA]",
        linhas=[topo("faixa"),
                secao(pilula("Inscrições abertas", escuro=True) + gap(20) + h1("A formação Club Martech abriu as portas", cor=W, tam=38) +
                      p("De executor de ferramenta a operador de sistema.", cor=W, tam=18, mb=0), fundo="v", pad="56px 40px 52px 40px"),
                secao(rotulo("Imagine") + p("[PRIMEIRO_NOME], imagine abrir o relatório e saber, antes da reunião, em que ponto o número se perdeu. Escolher a próxima ferramenta pelo que ela resolve no seu sistema, e não pela demonstração. Defender a decisão com argumento.", mb=0),
                      pad="40px 40px 32px 40px"),
                secao(rotulo("O que sustenta a promessa") + gap(8) + numeros([("+ de 15", "módulos, de martech a IA"), ("5", "áreas: marketing, tecnologia, dados, operação e negócio"), ("1", "mapa que conecta tudo")]), pad="0 40px 32px 40px"), fio(),
                secao(citacao(*CITACAO), pad="32px 40px 32px 40px"),
                secao(botao("Garantir minha inscrição", "[LINK_CTA]") + gap(12) + T("p", "Inscrições abertas até [DATA_REAL_DE_ENCERRAMENTO].", tam=14, lh=1.5, mb=0), pad="0 40px 40px 40px"), fio(),
                secao(assin(despedida="Abraço,"), pad="32px 40px 40px 40px")])

def fundo_ultima_chamada():
    mkt("email-fundo-ultima-chamada.html", grupo="Fundo · última chamada", funil="Fundo · último e-mail da turma (SÓ com encerramento real)",
        estrutura="Carta curta + P.S. (regra da redator-email: CTA em link, menção aos e-mails anteriores, P.S. obrigatório)",
        mapa="aviso do prazo · retomada sem argumento novo · link · assinatura · P.S. que desarma a pressão",
        gatilhos="Segurança (sem pressão: se não é o momento, tudo bem) · Preguiça (um clique) · Liberdade",
        descricao="Carta de quem assina, sem cartão nem botão, com P.S. Prazo só se for real.",
        assunto="Inscrições encerram hoje às [HORA]", preheader="Este é o último e-mail sobre esta turma.",
        variaveis="[HORA] [HORA_REAL_DE_ENCERRAMENTO] (só prazo real; urgência inventada é proibida pela marca) · [LINK_CTA]",
        linhas=[topo("carta"),
                secao(p("Oi, [PRIMEIRO_NOME].", mb=20) +
                      p("As inscrições desta turma da formação Club Martech encerram hoje, às [HORA_REAL_DE_ENCERRAMENTO].") +
                      p("Nos últimos e-mails eu falei do mapa e das + de 15 disciplinas. Hoje é só para avisar, sem argumento novo: se a formação fazia sentido para você, é agora.", mb=20) +
                      p(seta("Entrar na formação", "[LINK_CTA]", tam=16), mb=28) + assin(despedida="Abraço,") + gap(24) +
                      p(forte("P.S.:") + " não adianta entrar por pressão. Se não é o momento, este e-mail não muda isso, e tudo bem.", tam=15, mb=0),
                      pad="0 40px 40px 40px")])

def fundo_carrinho():
    m, camp = "automacao", "perene-checkout-abandonado"
    mkt("email-fundo-carrinho-abandonado.html", grupo="Fundo · carrinho abandonado", funil="Fundo · inscrição iniciada e não concluída (régua automática)",
        estrutura="PAS curto + ajuda (lembra o passo, oferece resposta à dúvida, retoma)", mapa="lembrete · oferta de ajuda · resumo do pedido · botão",
        gatilhos="Segurança (dúvida tem resposta) · Preguiça (retomar de onde parou)",
        descricao="Lembrete curto com resumo do pedido e botão para retomar. Link do checkout sem UTM.",
        assunto="Sua inscrição ficou pela metade", preheader="O link para retomar está aqui.", midia=m, campanha=camp,
        variaveis="[PRECO] [LINK_CHECKOUT] (plataforma de pagamento: sem UTM)",
        linhas=[topo("claro"),
                secao(rotulo("Inscrição") + h1("Sua inscrição ficou pela metade") +
                      p("[PRIMEIRO_NOME], você começou a inscrição na formação Club Martech e não concluiu.") +
                      p("Se travou em alguma coisa, como a forma de pagamento ou uma dúvida sobre o conteúdo, é só responder este e-mail.", mb=0), pad="40px 40px 32px 40px"),
                secao(dados([("Formação Club Martech", "[PRECO]")], cartao_=True), pad="0 40px 32px 40px"),
                secao(botao("Retomar a inscrição", "[LINK_CHECKOUT]"), pad="0 40px 40px 40px"),
                secao(assin(m, camp, despedida="Abraço,"), pad="0 40px 40px 40px")])

# ===================================================================================== produto
def produto_ferramenta():
    ferr = "/ferramenta/gerador-utms-qrcode/"
    exemplo = "https://seusite.com.br/?utm_source=linkedin&amp;utm_medium=social&amp;utm_campaign=2026-10-lancamento&amp;utm_content=post-texto"
    fab = [("Biblioteca de origens e mídias do GA4", "O canal não cai em Unassigned.", "O relatório mostra de onde veio cada visita."),
           ("Geração em massa", "Todas as combinações compatíveis de uma vez.", "A campanha sai igual em todos os canais."),
           ("Texto normalizado", "Minúsculas, sem acento, hífen no lugar de espaço.", "Lançamento e lancamento não viram duas campanhas."),
           ("QR Code por link", "PNG e SVG para baixar.", "O material impresso também entra na medição.")]
    linhas_fab = "".join(
        f'<div class="bd" style="{"border-top:1px solid " + BD + ";" if i else ""} padding:20px 0;">' +
        linha_icone(icone(f"{i + 1}", V, 32, raio=16, fonte=14), h3(f, mb=4) + T("p", a + " " + forte(b), tam=15, lh=1.55, mb=0), gap=16) + '</div>'
        for i, (f, a, b) in enumerate(fab))
    mkt("email-produto-lancamento-ferramenta.html", grupo="Produto · lançamento", funil="Topo · lançamento de produto gratuito (ferramenta do site)",
        estrutura="FAB (feature, advantage, benefit: o que faz, por que importa, o que muda para você)",
        mapa="destaque com o nome e a promessa · exemplo do resultado · quatro linhas FAB · botão",
        gatilhos="Preguiça (poupa a planilha de UTM) · Recompensa (gratuita) · Curiosidade · Segurança (o número fecha no GA4)",
        descricao="Lançamento da ferramenta real publicada em 2026-10-04: exemplo de link gerado e quatro linhas FAB numeradas.",
        assunto="Novo no site: gerador de UTMs em massa", preheader="Links padronizados para o GA4, com QR Code, de graça.",
        linhas=[topo("claro"),
                secao(pilula("Ferramenta nova", escuro=True) + gap(20) + h1("Gerador de UTMs com QR Code", cor=W, tam=36) +
                      p("Os links da campanha saem padronizados e em massa, com a origem e a mídia que o GA4 reconhece.", cor=W, tam=17, mb=0), fundo="v", pad="48px 40px 44px 40px", raio=20),
                secao(p("[PRIMEIRO_NOME], UTM escrita à mão é o jeito mais rápido de o relatório mentir: uma letra maiúscula e a campanha vira duas. O gerador resolve isso antes do link sair.", mb=24) +
                      codigo("Exemplo de link gerado", exemplo), pad="40px 40px 24px 40px"),
                secao(rotulo("O que faz e o que muda") + linhas_fab, pad="8px 40px 24px 40px"),
                secao(botao("Abrir o gerador", L(ferr, "botao-principal")), pad="0 40px 40px 40px"), fio(),
                secao(assin(despedida="Bons links,"), pad="32px 40px 40px 40px")])

def produto_novidade():
    def bloco(glifo, titulo, texto):
        return linha_icone(icone(glifo, V, 40), h3(titulo, mb=4) + T("p", texto, tam=15, lh=1.6, mb=0), gap=16)
    mkt("email-produto-novidade.html", grupo="Produto · novidade", funil="Pós-venda · novidade para quem já é aluno",
        estrutura="Release (o que mudou, por que mudou, como usar)", mapa="pílula e título · resumo · três blocos com ícone · botão",
        gatilhos="Curiosidade · Recompensa (o curso cresceu para quem já está dentro) · Pertencimento",
        descricao="Aviso de novidade de produto com três blocos de ícone. Estrutura das release notes.",
        assunto="Novidade na formação: [NOME_DA_NOVIDADE]", preheader="O que mudou, por que mudou e como usar.",
        variaveis="[NOME_DA_NOVIDADE] [RESUMO_EM_UMA_FRASE] [MODULO] [O_QUE_MUDOU] [POR_QUE_MUDOU] [COMO_USAR] [LINK_AREA_DO_ALUNO]",
        linhas=[topo("claro", "Para alunos"),
                secao(f'<p style="margin:0 0 16px 0;">{pilula("Novidade")}&nbsp; {pilula_tema("[MODULO]", V)}</p>' + h1("[NOME_DA_NOVIDADE]") + lead("[RESUMO_EM_UMA_FRASE]", mb=8),
                      pad="40px 40px 24px 40px"),
                secao(cartao(bloco(GLIFO["mais"], "O que mudou", "[O_QUE_MUDOU]") + gap(20) + bloco(GLIFO["pergunta"], "Por que mudou", "[POR_QUE_MUDOU]") + gap(20) +
                             bloco(GLIFO["seta"], "Como usar", "[COMO_USAR]"), pad="28px"), pad="0 40px 32px 40px"),
                secao(botao("Ver na área do aluno", "[LINK_AREA_DO_ALUNO]"), pad="0 40px 40px 40px"),
                secao(assin(despedida="Bons estudos,"), pad="0 40px 40px 40px")])

def produto_pre_lancamento():
    mkt("email-produto-pre-lancamento.html", grupo="Produto · pré-lançamento", moldura=True, funil="Topo e meio · aquecimento antes de abrir (lista de espera)",
        estrutura="Ciclo aberto (conta o problema, guarda o produto, convida para a lista)",
        mapa="frase em fundo preto · o problema que resolve · o que a lista recebe · botão",
        gatilhos="Curiosidade (ciclo aberto) · Vaidade (saber antes) · Pertencimento (a lista)",
        descricao="Teaser em fundo preto, sem revelar o produto, com lista do que quem entra na espera recebe.",
        assunto="Tem coisa nova chegando no Club Martech", preheader="Quem está na lista fica sabendo antes, com todos os detalhes.",
        variaveis="[PROBLEMA_QUE_RESOLVE] [DATA_DE_ABERTURA] [LINK_LISTA_DE_ESPERA] (com UTM)",
        linhas=[topo("faixa"),
                secao(rotulo("Em breve", cor=VC, mb=20) + h1("Uma coisa nova está chegando ao Club Martech.", cor=W, tam=40, xl=True, mb=20) +
                      p("Ainda não dá para contar tudo. Dá para contar o problema que ela resolve.", cor=W, tam=17, mb=0), fundo="k", pad="16px 40px 56px 40px"),
                secao(rotulo("O problema") + lead("[PROBLEMA_QUE_RESOLVE]", mb=28) +
                      rotulo("Quem entra na lista recebe") +
                      lista_icones(["O aviso da abertura antes de todo mundo", "Os detalhes completos: o que é, como funciona e quanto custa", "A data de abertura: [DATA_DE_ABERTURA]"]),
                      pad="48px 40px 24px 40px"),
                secao(botao("Entrar na lista de espera", "[LINK_LISTA_DE_ESPERA]"), pad="0 40px 40px 40px"),
                secao(assin(despedida="Abraço,"), pad="0 40px 40px 40px")])

# ===================================================================================== campanha
def campanha_promocional():
    cupom = (f'<table role="presentation" align="center" cellpadding="0" cellspacing="0" border="0" style="border-collapse:separate;"><tr>'
             f'<td align="center" style="border:2px dashed {V}; border-radius:14px; padding:18px 32px;">' +
             rotulo("Use o cupom", cor=VE, mb=6) + T("p", "[CUPOM]", tam=28, peso=700, lh=1.1, mb=0, extra="letter-spacing:3px; font-family:'Courier New', Courier, monospace;") +
             '</td></tr></table>')
    mkt("email-campanha-promocional.html", grupo="Campanha · promocional", funil="Fundo · campanha sazonal com cupom",
        estrutura="AIDA promocional (a condição em destaque, o cupom, o que está incluído, um botão)",
        mapa="faixa violeta centralizada com a condição (A) · cupom (I) · parágrafo e lista (D) · botão (A)",
        gatilhos="Ganância (a condição) · Recompensa · Segurança (validade e regra claras, sem letra miúda)",
        descricao="Layout centralizado em faixa violeta com cupom tracejado. Percentual e validade só reais.",
        assunto="[NOME_DA_CAMPANHA]: [CONDICAO] na formação", preheader="Cupom e validade aqui dentro. Sem letra miúda.", promocao=True,
        variaveis="[NOME_DA_CAMPANHA] [CONDICAO] [PERCENTUAL] [VALIDADE_REAL] [CUPOM] [CONDICOES_DO_CUPOM] [LINK_CTA]",
        linhas=[topo("claro"),
                secao(f'<div align="center">' + rotulo("[NOME_DA_CAMPANHA]", cor=W, mb=16) + h1("[PERCENTUAL]% na formação Club Martech", cor=W, tam=40, xl=True, mb=12) +
                      p("Válido até [VALIDADE_REAL].", cor=W, tam=17, mb=0) + '</div>', fundo="vs", pad="56px 40px 52px 40px", raio=20),
                secao(cupom + gap(16) + f'<div align="center">{T("p", "O desconto vale para [CONDICOES_DO_CUPOM].", tam=14, lh=1.5, mb=0)}</div>', pad="40px 40px 32px 40px"), fio(),
                secao(p("[PRIMEIRO_NOME], se você estava esperando o momento para entender o sistema inteiro, a condição é esta:", mb=20) +
                      lista_icones(["+ de 15 módulos, dos fundamentos de martech a IA", "O mapa que conecta marketing, dados e tecnologia", "[ACESSO_E_PRAZO]"]) + gap(12) +
                      botao("Usar meu cupom", "[LINK_CTA]", centro=True), pad="32px 40px 40px 40px"),
                secao(assin(despedida="Abraço,"), pad="0 40px 40px 40px")])

def campanha_reengajamento():
    mkt("email-campanha-reengajamento.html", grupo="Campanha · reengajamento", funil="Base inativa · limpeza e reativação",
        estrutura="Pergunta de permissão (reconhece o silêncio, pergunta, dá três saídas)", mapa="abertura sem culpa · pergunta · três escolhas · o que acontece sem resposta",
        gatilhos="Liberdade (você escolhe) · Segurança (sem ressentimento) · Pertencimento",
        descricao="Carta com três escolhas: continuar (botão), receber menos (botão vazado) ou sair (link).",
        assunto="Ainda faz sentido a gente aparecer aqui?", preheader="Um clique e a gente ajusta. Sem ressentimento.",
        variaveis="[LINK_CONTINUAR] [LINK_PREFERENCIAS] [PRAZO] (links da plataforma de disparo)",
        linhas=[topo("carta"),
                secao(p("Oi, [PRIMEIRO_NOME].", mb=20) +
                      p("Faz um tempo que você não abre os e-mails do Club Martech. Tudo bem: caixa de entrada cheia é a regra, não a exceção.") +
                      p("Antes de seguir mandando, a gente prefere perguntar:", mb=24) +
                      botao("Quero continuar recebendo", "[LINK_CONTINUAR]") + gap(12) + botao("Prefiro receber menos", "[LINK_PREFERENCIAS]", "contorno") + gap(16) +
                      p(link("Defina suas preferências de comunicação", "[LINK_PREFERENCIAS]"), tam=15, mb=24) +
                      p("Se você não escolher nada, a gente entende o recado e para de enviar em [PRAZO].", tam=15, mb=28) + assin(despedida="Abraço,"),
                      pad="0 40px 40px 40px")])

def gerar():
    conversao()
    topo_newsletter(); topo_boas_vindas(); topo_diagnostico(); topo_conteudo_tema()
    meio_convite_aula(); meio_comparativo(); meio_objecoes(); meio_manifesto()
    fundo_oferta(); fundo_abertura(); fundo_ultima_chamada(); fundo_carrinho()
    produto_ferramenta(); produto_novidade(); produto_pre_lancamento()
    campanha_promocional(); campanha_reengajamento()
