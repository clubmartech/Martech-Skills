#!/usr/bin/env python3
"""Validador de conteúdo do Club Martech: notícia, verbete ou artigo, antes de publicar.

Duas partes:
  1. Checagem do padrão (determinística): tamanho, voz, termos proibidos, estrutura, metadados,
     links com resposta 200, link-sources, categoria, tags, teto de mídia interna e nota de impacto.
  2. Fidelidade à fonte: cada número, percentual, valor e data do texto precisa aparecer em alguma
     fonte lida (arquivos passados em --fonte e, com --buscar-fontes, as URLs do link_sources).
     O que não aparece vira lista "conferir" com a frase onde está.

Post do próprio site usado como fonte de um número vai em meta.json, chave "fontes_internas": [url].
Números que o próprio texto calcula (exemplo numérico, diferença percentual) vão declarados em meta.json,
chave "calculos": ["0,796", "64%"], para não virar "sem fonte"; declarar é afirmar que a conta foi feita e conferida.

Uso:
  python3 validar_conteudo.py PASTA [--fonte arq.txt ...] [--buscar-fontes] [--sem-links] [--estrito] [--json]
PASTA tem o corpo (noticia.html ou conteudo.html) e meta.json. O tipo vem de meta.json
("tipo": "significado" | "post"; sem tipo = notícia) ou de --tipo.
Saída: relatório; código 1 se houver FALHA (com --estrito, item de fidelidade não achado também falha).
Só biblioteca padrão; PDF usa pdftotext se existir.
"""
import argparse, hashlib, html, json, os, re, subprocess, sys, tempfile, unicodedata, urllib.request
from pathlib import Path

# Domínio do seu site: define o que conta como link interno. Troque pelo seu.
DOMINIO_SITE = "clubmartech.com.br"

LIMITES = {"noticia": (600, 800), "verbete": (600, 900), "artigo": (1600, 2100)}
PROIBIDOS = ["solução completa", "imperdível", "revolucionári", "repertório", "maturidade", "visão sistêmica",
             "não é sobre"]
VOZ_FALHA = [r"\bnós\b", r"\bnossa?s?\b", r"\bnosso?s?\b"]
BORDOES = ["Na prática", "O próximo marco", "A gente acompanha", "Até lá", "Vale lembrar", "Em resumo", "Em suma"]
ROBO_403 = ("openai.com", "apiiro.com", "sec.gov", "canva.com", "make.com", "tripadvisor.com", "medium.com",
            "mckinsey.com", "bnpparibas.com", "bnpparibas", "mastercard.com", "apnews.com")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_0) AppleWebKit/537.36 Chrome/130 Safari/537.36"
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]
MONTHS = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"]


class Relatorio:
    def __init__(s): s.itens = []
    def add(s, nivel, area, msg): s.itens.append((nivel, area, msg))
    def falhas(s): return [i for i in s.itens if i[0] == "FALHA"]


def texto_visivel(h):
    h = re.sub(r"<!--.*?-->", " ", h, flags=re.S)
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", h, flags=re.S | re.I)
    t = re.sub(r"<[^>]+>", " ", h)
    return " ".join(html.unescape(t).split())


def frases(t):
    return re.split(r"(?<=[.!?;:])\s+", t)


# ---------- 1. checagem do padrão ----------
def checar_blocos(corpo, rel):
    """Marcação dos blocos do Gutenberg (elementos-estilizados.md §8): o editor só aceita o HTML idêntico ao save()
    do bloco. Padrões que já invalidaram milhares de posts num acervo real."""
    if "<!-- wp:" not in corpo:
        rel.add("AVISO", "blocos", "corpo sem blocos do Gutenberg (o site usa blocos nativos)")
        return
    erros = []
    for m in re.finditer(r"<!-- wp:image\b.*?<!-- /wp:image -->", corpo, re.S):
        b = m.group(0)
        if re.search(r"<img\b[^>]*\s(width|height|loading|decoding)=", b): erros.append("imagem com width/height/loading/decoding no <img>")
        if "<figcaption" in b and 'class="wp-element-caption"' not in b: erros.append("legenda da imagem sem class wp-element-caption")
    if re.search(r'<figure class="wp-block-table[^"]*"[^>]*\s(tabindex|role|aria-label)=', corpo): erros.append("tabela com tabindex/role/aria-label gravados (vêm da renderização)")
    if re.search(r"<!-- wp:heading -->\s*<h[3-6]", corpo): erros.append("título H3–H6 sem {\"level\":N} no comentário")
    if re.search(r"<!-- wp:list -->\s*<ol", corpo): erros.append("lista numerada sem {\"ordered\":true}")
    if re.search(r"<(ul|ol) class=\"wp-block-list\"[^>]*>\s*<li", corpo): erros.append("item de lista sem o bloco <!-- wp:list-item -->")
    if re.search(r'<blockquote class="wp-block-quote[^"]*">\s*<p', corpo): erros.append("citação com <p> solto (o parágrafo é bloco interno)")
    if re.search(r'<!-- wp:code -->\s*<pre[^>]*><code class=', corpo): erros.append("bloco de código com class no <code>")
    abre = re.findall(r"<!-- wp:([a-z0-9/-]+)(?: \{.*?\})? -->", corpo)
    fecha = re.findall(r"<!-- /wp:([a-z0-9/-]+) -->", corpo)
    for nome in sorted(set(abre) | set(fecha)):
        if abre.count(nome) != fecha.count(nome): erros.append(f"bloco {nome}: {abre.count(nome)} aberturas e {fecha.count(nome)} fechamentos")
    for e in sorted(set(erros)): rel.add("FALHA", "blocos", e)
    if "<!-- wp:html" in corpo: rel.add("AVISO", "blocos", "bloco HTML: conteúdo novo nasce em blocos nativos")
    if not erros: rel.add("OK", "blocos", "marcação dos blocos no padrão do save() (conferir isValid no editor quando houver bloco com atributos de estilo)")


def checar_impacto(tipo, meta, rel):
    """Índice de impacto (SKILL.md, seção "Publicar", item 7).
    meta.json: "impacto": {"nota": 1-10, "motivo": "...", "posts": [ids]} ou as chaves cmt_impacto,
    cmt_impacto_motivo e cmt_impacto_posts. Notícia sem nota reprova; artigo sem nota avisa; verbete não tem."""
    if tipo == "verbete": return
    imp = meta.get("impacto") or {}
    nota = imp.get("nota", meta.get("cmt_impacto"))
    motivo = (imp.get("motivo", meta.get("cmt_impacto_motivo")) or "").strip()
    posts = imp.get("posts", meta.get("cmt_impacto_posts")) or []
    if nota in (None, "", 0):
        rel.add("FALHA" if tipo == "noticia" else "AVISO", "impacto", "sem nota de impacto (impacto.nota de 1 a 10, motivo e posts)")
        return
    try: nota = int(nota)
    except (TypeError, ValueError): rel.add("FALHA", "impacto", f"nota de impacto inválida: {nota!r}"); return
    if not 1 <= nota <= 10: rel.add("FALHA", "impacto", f"nota de impacto fora de 1–10: {nota}"); return
    if not motivo: rel.add("AVISO", "impacto", "nota sem motivo (nível do fato + ajustes, em uma linha)")
    else: rel.add("OK", "impacto", f"nota {nota}: {motivo[:90]}")
    if nota >= 6 and not posts:
        rel.add("CONFERIR", "impacto", f"nota {nota} sem posts afetados: confirme que nenhum post tem o fato como assunto central")
    if nota < 6 and posts:
        rel.add("AVISO", "impacto", f"nota {nota} abaixo do alerta (6): os {len(posts)} posts informados não recebem nada")
    if nota >= 8 and posts:
        rel.add("CONFERIR", "impacto", f"nota {nota} muda post publicado: caixa automática em {len(posts)} post(s) ({', '.join(map(str, posts))}); cite no fim da rodada")


def checar_padrao(tipo, corpo, meta, rel, links=True):
    t = texto_visivel(corpo)
    n = len(texto_visivel(re.sub(r"<figcaption.*?</figcaption>", " ", corpo, flags=re.S)).split())
    lo, hi = LIMITES[tipo]
    rel.add("OK" if lo <= n <= hi else "FALHA", "tamanho", f"{n} palavras (faixa {lo}–{hi})")
    if re.search(r"[—–]", t): rel.add("FALHA", "voz", "travessão no texto visível: " + ", ".join(sorted({f for f in frases(t) if re.search('[—–]', f)}))[:200])
    if '"' in t: rel.add("FALHA", "voz", f"{t.count(chr(34))} aspas retas no texto visível (use &#8220; e &#8221;)")
    if re.search("[\U0001F300-\U0001FAFF☀-➿]", t): rel.add("FALHA", "voz", "emoji no texto")
    baixo = t.lower()
    for p in PROIBIDOS:
        if p in baixo: rel.add("FALHA", "voz", f"termo proibido: {p}")
    for p in VOZ_FALHA:
        m = re.search(p, baixo)
        if m: rel.add("FALHA", "voz", f"primeira pessoa do plural ({m.group(0)}): use \"a gente\" ou \"o Club Martech\"")
    for b in BORDOES:
        if re.search(r"\b" + re.escape(b.lower()) + r"\b", baixo): rel.add("AVISO", "voz", f"bordão de fecho: {b}")
    if re.search(r"\bstack\b", baixo) and tipo != "artigo": rel.add("AVISO", "voz", "\"stack\" fora de conteúdo técnico")

    h2 = [texto_visivel(x) for x in re.findall(r"<h2[^>]*>(.*?)</h2>", corpo, re.S)]
    if tipo == "noticia":
        if not any(x.strip().lower().startswith("e agora") for x in h2): rel.add("FALHA", "estrutura", "falta o H2 final \"E agora?\"")
        if re.search(r"Consulte (as|o) (refer|artigo)", t, re.I): rel.add("FALHA", "estrutura", "bloco de referências no corpo (vai só no link-sources)")
        if "<h1" in corpo.lower(): rel.add("FALHA", "estrutura", "<h1> no corpo")
    if tipo == "verbete" and len(h2) != 10: rel.add("AVISO", "estrutura", f"{len(h2)} H2 (o verbete usa 10 fixos)")
    if tipo == "artigo":
        if not 6 <= len(h2) <= 8: rel.add("AVISO", "estrutura", f"{len(h2)} H2 (artigo usa 6 a 8)")
        if "<table" not in corpo.lower(): rel.add("AVISO", "estrutura", "artigo sem tabela")

    # metadados
    def faixa(campo, lo_, hi_, nivel="FALHA"):
        v = meta.get(campo)
        if not v: rel.add(nivel, "meta", f"{campo} vazio"); return
        rel.add("OK" if lo_ <= len(v) <= hi_ else nivel, "meta", f"{campo}: {len(v)} caracteres (faixa {lo_}–{hi_})")
    faixa("excerpt", 40, 160)
    faixa("meta_title", 2 if tipo == "verbete" else 10, 60)
    faixa("meta_description", 150, 160, "AVISO")
    if not meta.get("focus_keyword"): rel.add("AVISO", "meta", "focus_keyword vazio")
    for c in ("titulo", "excerpt", "meta_title", "meta_description"):
        v = meta.get(c) or ""
        if re.search(r"[—–]", v): rel.add("FALHA", "meta", f"travessão em {c}")
    if tipo == "noticia":
        if not (meta.get("category_id") or meta.get("category_term")): rel.add("FALHA", "meta", "sem categoria (category_id/category_term)")
        tags = meta.get("tags") or []
        rel.add("OK" if 6 <= len(tags) <= 10 else "AVISO", "meta", f"{len(tags)} tags (faixa 6–10)")
    ls = meta.get("link_sources") or []
    if tipo == "noticia" and len(ls) < 2: rel.add("FALHA", "fontes", "link_sources com menos de 2 itens (oficial + fonte primária)")
    if not ls and tipo != "noticia": rel.add("AVISO", "fontes", "link_sources vazio")

    checar_impacto(tipo, meta, rel)
    checar_blocos(corpo, rel)

    # mídia interna (redacao-editorial/references/midia-interna.md)
    visuais = len(re.findall(r"<figure[^>]*wp-block-image|<!-- wp:image", corpo))
    visuais = len(re.findall(r"<img\b", corpo)) or visuais
    embeds = len(re.findall(r"<!-- wp:embed|<iframe\b", corpo))
    teto = {"noticia": 1, "verbete": 1, "artigo": n // 700}[tipo]
    # notícia de evolução (nova versão): bloco "O que mudou em relação a…" e até 2 visuais extras (references/noticia.md)
    evo = meta.get("evolucao")
    titulo = meta.get("titulo", "")
    if tipo == "noticia":
        tem_bloco = re.search(r"<h2[^>]*>\s*O que mudou", corpo, re.I)
        if evo:
            teto += 2
            rel.add("OK" if tem_bloco else "FALHA", "evolução",
                    "bloco \"O que mudou em relação a…\" presente" if tem_bloco else "meta evolucao declarado sem o H2 \"O que mudou em relação a…\"")
        elif re.search(r"\b(v?\d+\.\d+|nova versão|novo modelo|atualiza)\b", titulo, re.I) and not tem_bloco:
            rel.add("AVISO", "evolução", "título parece de nova versão: incluir o bloco \"O que mudou em relação a…\" e o meta evolucao")
    rel.add("OK" if visuais <= teto else "FALHA", "mídia", f"{visuais} visual(is) interno(s), teto {teto}")
    if embeds > 1: rel.add("FALHA", "mídia", f"{embeds} embeds (teto 1)")
    for alt in re.findall(r"<img[^>]*?alt=\"([^\"]*)\"", corpo):
        if len(alt) < 25: rel.add("AVISO", "mídia", f"alt curto demais: \"{alt}\"")
    for fig in re.findall(r"<figure[^>]*wp-block-image.*?</figure>", corpo, re.S):
        if "<figcaption" not in fig: rel.add("AVISO", "mídia", "imagem sem legenda (figcaption)")

    # links
    hrefs = sorted(set(re.findall(r'href="([^"]+)"', corpo)))
    internos = [u for u in hrefs if DOMINIO_SITE in u]
    if tipo == "noticia" and len(internos) < 2: rel.add("AVISO", "links", f"{len(internos)} link(s) interno(s) (notícia usa 2 ou 3)")
    if links:
        for u in sorted(set(hrefs) | {x.get("source_news", "") for x in ls if x.get("source_news")}):
            c = status(u)
            if c == 200: continue
            if c in (0, 401, 403, 429) and any(d in u for d in ROBO_403):
                rel.add("AVISO", "links", f"{c} (bloqueio a robô conhecido; confirmar no navegador): {u}")
            else:
                rel.add("FALHA", "links", f"{c}: {u}")
    return t


def status(u):
    try:
        req = urllib.request.Request(u, headers={"User-Agent": UA}, method="GET")
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 0


# ---------- 2. fidelidade à fonte ----------
def ler_fonte(caminho):
    p = Path(caminho)
    if p.suffix.lower() == ".pdf":
        try:
            return subprocess.run(["pdftotext", str(p), "-"], capture_output=True, text=True, timeout=120).stdout
        except Exception:
            return ""
    s = p.read_text(errors="ignore")
    return texto_visivel(s) if p.suffix.lower() in (".html", ".htm") else s


def baixar(u, cache):
    m = re.match(r"https?://aclanthology\.org/([A-Z0-9.-]+?)/?$", u)
    if m: u = f"https://aclanthology.org/{m.group(1)}.pdf"
    u = re.sub(r"arxiv\.org/abs/", "arxiv.org/pdf/", u)
    cache.mkdir(parents=True, exist_ok=True)
    f = cache / hashlib.md5(u.encode()).hexdigest()
    if f.exists(): return f.read_text(errors="ignore")
    try:
        req = urllib.request.Request(u, headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=40) as r:
            raw = r.read()
            ct = r.headers.get("Content-Type", "")
    except Exception:
        return ""   # sem cache: tenta de novo na próxima rodada
    if "pdf" in ct or u.lower().endswith(".pdf"):
        tmp = f.with_suffix(".pdf"); tmp.write_bytes(raw)
        txt = ler_fonte(tmp)
    else:
        txt = texto_visivel(raw.decode("utf-8", errors="ignore"))
    f.write_text(txt)
    return txt


def sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


NUM = re.compile(r"(?<![\w/])(\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+,\d+|\d+(?:\.\d+)?)(\s?%|\s?(?:mil|milh(?:ão|ões)|bilh(?:ão|ões)|trilh(?:ão|ões)))?(?![\w/])")
DATA = re.compile(r"\b(\d{1,2})/(\d{1,2})/(\d{4})\b|\b(\d{1,2})º? de (" + "|".join(MESES) + r")(?: de (\d{4}))?", re.I)


def variantes_num(tok):
    """'1.122' -> {1122, 1,122, 1.122}; '0,89' -> {0,89, 0.89}; '369,5' -> {369,5 369.5}."""
    v = {tok}
    if re.fullmatch(r"\d{1,3}(?:\.\d{3})+", tok):
        d = tok.replace(".", ""); v |= {d, tok.replace(".", ",")}
    elif re.fullmatch(r"\d{1,3}(?:\.\d{3})+,\d+", tok):
        a = tok.replace(".", "").replace(",", "."); v |= {a, tok.replace(".", "#").replace(",", ".").replace("#", ",")}
    elif "," in tok:
        v.add(tok.replace(",", "."))
    return v


def checar_fidelidade(t, fontes_txt, rel, calculados=()):
    base = " " + " ".join(fontes_txt) + " " + " ".join(str(c) for c in calculados) + " "
    base_l = sem_acento(base)
    nao = []
    vistos = set()
    t = re.sub(r"Reprodu[cç][aã]o:[^.<\n]*?\d{1,2}/\d{1,2}/\d{4}", "", t)  # crédito de print: data da captura, não fato
    for fr in frases(t):
        for m in NUM.finditer(fr):
            tok, unid = m.group(1), (m.group(2) or "").strip()
            bruto = tok.replace(".", "").replace(",", ".")
            try: val = float(bruto)
            except ValueError: continue
            if not unid and float(val).is_integer() and val < 13: continue   # contagens pequenas e ordinais
            if not unid and 1990 <= val <= 2035 and float(val).is_integer(): continue  # anos tratados como datas
            chave = tok + unid
            if chave in vistos: continue
            vistos.add(chave)
            pats = [re.compile(r"(?<![\d.,])" + re.escape(x) + r"(?![\d])") for x in variantes_num(tok)]
            if any(str(c) in variantes_num(tok) for c in calculados):
                continue
            onde = [(f, m2.start()) for f in fontes_txt for p in pats for m2 in p.finditer(f)]
            if not onde:
                nao.append((chave, fr)); continue
            # número decimal sem unidade achado só em fonte longa, longe dos outros números da frase: pode ser coincidência de tabela
            if "," in tok and not unid and all(len(f) > 40000 for f, _ in onde):
                outros = [o.group(1) for o in NUM.finditer(fr) if o.group(1) != tok]
                perto = any(any(re.search(r"(?<![\d.,])" + re.escape(x) + r"(?![\d])", f[max(0, i - 400):i + 400])
                                for x in variantes_num(o)) for f, i in onde for o in outros)
                if outros and not perto:
                    nao.append((chave + " (possível coincidência: só aparece em tabela de fonte longa)", fr))
        for m in DATA.finditer(fr):
            if m.group(1):
                d, mo, a = int(m.group(1)), int(m.group(2)), m.group(3)
            else:
                d, mo, a = int(m.group(4)), MESES.index(m.group(5).lower()) + 1, m.group(6)
            if not 1 <= mo <= 12: continue
            pad = [f"{d:02d}/{mo:02d}", f"{d}/{mo}", f"{a}-{mo:02d}-{d:02d}" if a else "@@", f"{d} de {MESES[mo-1]}",
                   f"{MONTHS[mo-1]} {d}", f"{d} {MONTHS[mo-1]}", f"{MONTHS[mo-1][:3]} {d}", f"{d} {MONTHS[mo-1][:3]}",
                   f"{MONTHS[mo-1][:3]}. {d}", f"{mo:02d}/{d:02d}/{a}" if a else "@@"]
            chave = f"data {d:02d}/{mo:02d}" + (f"/{a}" if a else "")
            if chave in vistos: continue
            vistos.add(chave)
            if not any(sem_acento(p) in base_l for p in pad): nao.append((chave, fr))
    if not fontes_txt:
        rel.add("AVISO", "fidelidade", "nenhuma fonte lida: passe --fonte ou --buscar-fontes")
        return nao
    total = len(vistos)
    rel.add("OK" if not nao else "AVISO", "fidelidade", f"{total - len(nao)} de {total} números e datas achados nas fontes")
    for chave, fr in nao:
        rel.add("CONFERIR", "fidelidade", f"{chave} → \"{fr[:180]}\"")
    return nao


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pasta")
    ap.add_argument("--tipo", choices=list(LIMITES))
    ap.add_argument("--fonte", action="append", default=[], help="arquivo da fonte lida (txt, md, html, pdf); repetir")
    ap.add_argument("--buscar-fontes", action="store_true", help="baixa as URLs do link_sources para a fidelidade")
    ap.add_argument("--sem-links", action="store_true", help="não testa os links (sem rede)")
    ap.add_argument("--estrito", action="store_true", help="número sem fonte também reprova")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    pasta = Path(a.pasta).expanduser()
    corpo_p = next((pasta / n for n in ("noticia.html", "conteudo.html") if (pasta / n).exists()), None)
    if not corpo_p: sys.exit(f"sem noticia.html ou conteudo.html em {pasta}")
    meta = json.loads((pasta / "meta.json").read_text()) if (pasta / "meta.json").exists() else {}
    tipo = a.tipo or {"significado": "verbete", "post": "artigo"}.get(meta.get("tipo"), "noticia")
    rel = Relatorio()
    t = checar_padrao(tipo, corpo_p.read_text(), meta, rel, links=not a.sem_links)
    fontes = [ler_fonte(f) for f in a.fonte]
    if a.buscar_fontes:
        cache = Path(tempfile.gettempdir()) / "cmt-validar-cache"
        for x in meta.get("link_sources") or []:
            u = x.get("source_news")
            if u and DOMINIO_SITE not in u:
                txt = baixar(u, cache)
                if len(txt) < 500:
                    rel.add("AVISO", "fidelidade", f"fonte não lida (bloqueio ou página vazia): {u}; leia no navegador e passe o texto em --fonte")
                fontes.append(txt)
    # post já publicado do próprio site só conta como fonte quando declarado em meta.json "fontes_internas"
    # (evita que peças do mesmo lote confirmem umas às outras)
    for u in meta.get("fontes_internas") or []:
        txt = baixar(u, Path(tempfile.gettempdir()) / "cmt-validar-cache")
        if len(txt) < 500: rel.add("AVISO", "fidelidade", f"fonte interna não lida: {u}")
        fontes.append(txt)
    calc = meta.get("calculos") or []
    if calc: rel.add("OK", "fidelidade", f"{len(calc)} número(s) declarado(s) como cálculo próprio em meta.json \"calculos\"")
    nao = checar_fidelidade(t, [f for f in fontes if f], rel, calc)
    falhou = bool(rel.falhas()) or (a.estrito and bool(nao))
    if a.json:
        print(json.dumps({"pasta": str(pasta), "tipo": tipo, "aprovado": not falhou,
                          "itens": [dict(nivel=n, area=ar, msg=m) for n, ar, m in rel.itens]}, ensure_ascii=False, indent=1))
    else:
        print(f"== {pasta.name} ({tipo})")
        for n, ar, m in rel.itens:
            print(f"  {n:<9} {ar:<11} {m}")
        print("  RESULTADO:", "REPROVADO" if falhou else "APROVADO", "(itens CONFERIR pedem leitura humana)" if nao else "")
    sys.exit(1 if falhou else 0)


if __name__ == "__main__":
    main()
