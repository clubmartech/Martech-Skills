"""
Base de infográficos Club Martech — 1080×1350.

Importe daqui em vez de recriar CSS, cabeçalho, rodapé e ícones a cada peça:

    import sys; sys.path.insert(0, "<skill>/scripts")
    from base import CSS, head, foot, ico, render, V, MINT, PINK, BLUE, AMBER, LAV

    peca = f'''<div class="card light">
    {head("título da peça", "categoria · subtítulo")}
    <div class="main"> ... </div>
    {foot("frase de fechamento")}
    </div>'''

    render([peca], "saida")     # 1 peça  → saida.html + saida.png
                                # N peças → saida.html + saida_1.png, saida_2.png, …
"""
import base64, json, os, re, shutil, subprocess, sys
from pathlib import Path


SKILL_DIR = Path(__file__).resolve().parent.parent
ICONS_JSON = SKILL_DIR / "assets/icones.json"

# Logo da marca: coloque os arquivos em assets/logo/ ou aponte INFOGRAFICO_LOGO_DIR
# para a pasta onde eles estão. Nomes esperados (troque pelas variáveis abaixo):
#   logo.png         → versão para fundo claro
#   logo-escuro.png  → versão para fundo escuro
# Sem os arquivos, a peça sai com um marcador "logo" no lugar, para você trocar depois.
LOGO_DIR = Path(os.environ.get("INFOGRAFICO_LOGO_DIR", SKILL_DIR / "assets/logo"))
LOGO_CLARO = os.environ.get("INFOGRAFICO_LOGO", "logo.png")
LOGO_ESCURO = os.environ.get("INFOGRAFICO_LOGO_ESCURO", "logo-escuro.png")


def _achar_chrome() -> str:
    """Chrome/Chromium para o screenshot. Defina CHROME se o seu estiver em outro lugar."""
    env = os.environ.get("CHROME")
    if env:
        return env
    mac = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    if Path(mac).exists():
        return mac
    for nome in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        achado = shutil.which(nome)
        if achado:
            return achado
    return mac


CHROME = _achar_chrome()

# ── Paleta oficial Club Martech ──────────────────────────────────────
# Doze cores, nesta ordem de matiz. Nunca invente um tom: se falta uma cor,
# use outra daqui ou a versão escurecida — que preserva o matiz e só ajusta
# a luminosidade para dar contraste ≥4.5:1 sobre branco.
LIMA   = "#DAFF8D"; MENTA  = "#5BFCAF"; CIANO  = "#7CDEF8"; PERI   = "#94ABFF"
AZUL   = "#0D81FF"; AZULP  = "#2C4EF6"; VIOLETA= "#7B63FF"; LILAS  = "#BC83FF"
ROSA   = "#FC7EBB"; FUCSIA = "#FF3A90"; VERMELHO="#FF4040"; CORALO = "#FE766D"

# Marca — sempre presente, independente da semântica
V     = "#7B63FF"   # violeta primário: barra de assinatura, numerais, destaques
LAV   = "#9B8AFF"   # lavanda: apoio sobre fundo escuro

# Usadas por validar.py (checagem de matiz/paleta da peça exportada)
PALETA    = [LIMA, MENTA, CIANO, PERI, AZUL, AZULP, VIOLETA, LILAS, ROSA, FUCSIA, VERMELHO, CORALO]
PRIMARIAS = [V]

# ── Escala semântica ─────────────────────────────────────────────────
# A cor comunica ESTADO. Use sempre nesta ordem — o leitor lê a cor antes do texto:
#
#   roxo     → melhor estado possível        verde  → transição positiva
#   azul     → transição em andamento        lima   → atenção / alerta
#   vermelho → atenção negativa              coral  → negativo suave
#   cinza    → nulo / inexistente
#
# Sufixo G = tom puro, para FUNDO ESCURO e para bordas/preenchimentos.
# Sem sufixo = mesmo matiz escurecido, para TEXTO sobre FUNDO CLARO.
OTIMOG   = "#7B63FF";  OTIMO   = "#7157FF"   # roxo    — o estado desejável
BOMG     = "#5BFCAF";  BOM     = "#028748"   # verde   — melhorou, caminho certo
ANDAMENTOG="#0D81FF";  ANDAMENTO="#0070EB"   # azul    — em progresso, neutro-positivo
ALERTAG  = "#DAFF8D";  ALERTA  = "#568000"   # lima    — cuidado, ainda não é erro
RUIMG    = "#FE766D";  RUIM    = "#E91002"   # coral   — negativo, mas contornável
CRITICOG = "#FF4040";  CRITICO = "#EB0000"   # vermelho— negativo grave
NULOG    = "#8A8A99";  NULO    = "#747486"   # cinza   — ausente, inexistente

# Apoio sem carga semântica (use quando a cor é só distinção visual, não estado)
CYANG = "#7CDEF8"; CYAN = "#0980A0"
PINKG = "#FC7EBB"; PINK = "#E50572"
LILAC = "#BC83FF"; PERIG = "#94ABFF"; BLUED = "#2C4EF6"

# Compatibilidade com geradores antigos
MINTG = BOMG;  MINT = BOM;  CORALG = RUIMG;  CORAL = RUIM
BLUE  = ANDAMENTOG;  RED = CRITICOG;  AMBER = ALERTAG

def _logo_uri(nome: str) -> str:
    arquivo = LOGO_DIR / nome
    if arquivo.exists():
        tipo = "svg+xml" if arquivo.suffix.lower() == ".svg" else arquivo.suffix.lower().lstrip(".")
        return f"data:image/{tipo};base64," + base64.b64encode(arquivo.read_bytes()).decode()
    print(f"Aviso: logo não encontrado em {arquivo}; usando marcador. Veja LOGO_DIR em base.py.", file=sys.stderr)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="230" height="60">'
           '<rect width="230" height="60" rx="6" fill="#7B63FF"/>'
           '<text x="115" y="38" font-family="sans-serif" font-size="22" fill="#fff" '
           'text-anchor="middle">logo</text></svg>')
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode()).decode()


_LB = _logo_uri(LOGO_CLARO)
_LW = _logo_uri(LOGO_ESCURO)
GEOM = json.loads(ICONS_JSON.read_text())


def ico(name: str, size: int = 40, color: str = V, sw: float = 2) -> str:
    """SVG inline de um ícone. Nomes disponíveis: veja assets/icones.json."""
    if name not in GEOM:
        raise KeyError(f"ícone '{name}' não existe. Disponíveis: {', '.join(sorted(GEOM))}")
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">{GEOM[name]}</svg>')


def head(titulo: str, label: str, dark: bool = False) -> str:
    """Cabeçalho: barra violeta + título em caixa baixa + eyebrow.
    Use <br> no título para controlar a quebra — deixar quebrar sozinho produz quebras ruins."""
    op = ' style="opacity:.5"' if dark else ""
    return (f'<div class="ttlwrap"><div class="bar"></div><h1>{titulo}</h1></div>'
            f'<div class="lbl"{op}>{label}</div>')


def foot(txt: str, dark: bool = False) -> str:
    """Rodapé: frase de fechamento à esquerda, logo à direita (115px)."""
    return (f'<div class="footrow"><div class="foot">{txt}</div>'
            f'<img class="logo" src="{_LB}"></div>')


def foot_fonte(txt: str, fonte: str, dark: bool = False) -> str:
    """Rodapé com CITAÇÃO DE FONTE — obrigatório em toda peça que traz dado.

    Um número sem fonte é uma afirmação sem lastro: a peça circula sozinha e
    ninguém pode conferir. Cite instituição, nome do estudo e ano, e use
    apenas fontes reais que você verificou.

        foot_fonte('a frase de fechamento',
                   'Gartner, 2025 Marketing Technology Survey')
    """
    op = ".38" if not dark else ".42"
    return (f'<div class="footrow" style="align-items:flex-end">'
            f'<div style="flex:1"><div class="foot">{txt}</div>'
            f'<div style="font-size:15px;opacity:{op};margin-top:8px;letter-spacing:.2px">'
            f'Fonte: {fonte}</div></div>'
            f'<img class="logo" src="{_LB}"></div>')


def edhead(esq: str, dir_: str, dark: bool = False) -> str:
    """Cabeçalho do registro editorial: metadados em caixa alta nas extremidades."""
    op = ".45" if dark else ".42"
    return (f'<div class="edhead" style="opacity:{op}">'
            f'<span>{esq}</span><span style="text-align:right">{dir_}</span></div>')


def edfoot(esq: str, dark: bool = False) -> str:
    """Rodapé editorial: metadado à esquerda, LOGO à direita.

    O logo é obrigatório em toda peça — a assinatura em texto não substitui a marca.
    """
    op = ".45" if dark else ".42"
    return (f'<div class="edfoot"><span style="opacity:{op}">{esq}</span>'
            f'<img class="logo" src="{_LB}"></div>')


CSS = """
@import url('https://fonts.googleapis.com/css2?family=Work+Sans:wght@300;400;500;600;700;800;900&display=swap');
*{margin:0;padding:0;box-sizing:border-box}
body{background:#1a1a1a;font-family:'Work Sans',sans-serif;padding:40px;
     display:flex;flex-direction:column;gap:48px;align-items:center}

/* O card é flex-column e .main tem flex:1 — é isso que permite o conteúdo
   crescer até o rodapé em vez de deixar sobra. */
.card{width:1080px;height:1350px;padding:64px;position:relative;overflow:hidden;
      flex-shrink:0;display:flex;flex-direction:column}
.light{background:#FFFFFF;color:#000}
.dark{background:#000000;color:#FFF}
.main{flex:1;display:flex;flex-direction:column;min-height:0}

.ttlwrap{display:flex;gap:24px;align-items:stretch;margin-bottom:14px}
.bar{width:10px;background:#7B63FF;flex-shrink:0}
h1{font-size:70px;font-weight:600;letter-spacing:-1px;line-height:1.02;text-transform:lowercase}
.lbl{font-size:13px;letter-spacing:3px;text-transform:uppercase;opacity:.45;font-weight:600;margin-bottom:36px}

.footrow{display:flex;justify-content:space-between;align-items:flex-end;gap:28px;
         margin-top:auto;padding-top:26px}
.foot{font-size:20px;opacity:.55;flex:1}
.logo{width:115px;flex-shrink:0}.dark .logo{background:#FFFFFF;padding:8px;border-radius:6px;box-sizing:content-box}

.pill{background:#7B63FF;color:#fff;border-radius:3px;padding:2px 14px;display:inline-block}
.tag{font-size:21px;font-weight:600;letter-spacing:2px;text-transform:uppercase}
.body{font-size:23px;font-weight:400;line-height:1.5}
.cardbox{border-radius:16px;padding:28px}
.lb{border:1px solid rgba(0,0,0,0.10)}
.db{border:1px solid rgba(255,255,255,0.14)}
.step{width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;
      font-size:19px;font-weight:600;color:#fff;flex-shrink:0}
.nlbl{font-size:19px;font-weight:600;letter-spacing:-.2px;line-height:1.2}
.nsub{font-size:16px;line-height:1.35;opacity:.6}

/* Registro editorial — cabeçalho/rodapé de metadados. O rodapé leva o logo. */
.edhead{display:flex;justify-content:space-between;align-items:baseline;gap:24px;
        font-size:15px;letter-spacing:2px;text-transform:uppercase;font-weight:600;
        padding-bottom:18px}
.edfoot{display:flex;justify-content:space-between;align-items:flex-end;gap:24px;
        font-size:15px;letter-spacing:2px;text-transform:uppercase;font-weight:600;
        margin-top:auto;padding-top:22px}
"""


def inverter_tema(html: str) -> str:
    """Gera a variante de tema oposto de uma peça já montada.

    Toda peça deve existir nas duas versões — o feed alterna claro e escuro, e
    a mesma ideia precisa funcionar nos dois fundos. Em vez de escrever a peça
    duas vezes, monte uma e chame esta função para a outra.

    O que muda: a classe do card, o logo, os tons de borda/opacidade e a
    variante de cada cor semântica (sufixo G ↔ escurecida). O que NÃO muda: o
    matiz. Verde continua verde, vermelho continua vermelho — só a luminosidade
    é ajustada para manter contraste ≥4.5:1 no novo fundo.
    """
    escuro_para_claro = 'class="card dark"' in html

    if escuro_para_claro:
        pares = [
            ('class="card dark"', 'class="card light"'),
            # bordas e superfícies
            ('rgba(255,255,255,.14)', 'rgba(11,10,16,.12)'),
            ('rgba(255,255,255,.10)', 'rgba(11,10,16,.10)'),
            ('rgba(255,255,255,.12)', 'rgba(11,10,16,.10)'),
            ('rgba(255,255,255,.07)', 'rgba(11,10,16,.06)'),
            ('rgba(255,255,255,.06)', 'rgba(11,10,16,.05)'),
            ('rgba(255,255,255,.035)', 'rgba(11,10,16,.03)'),
            ('rgba(255,255,255,.22)', 'rgba(11,10,16,.20)'),
            ('rgba(255,255,255,.20)', 'rgba(11,10,16,.18)'),
            ('rgba(255,255,255,.45)', 'rgba(11,10,16,.45)'),
            ('rgba(255,255,255,.55)', 'rgba(11,10,16,.55)'),
            ('rgba(255,255,255,.72)', 'rgba(11,10,16,.70)'),
            ('rgba(245,243,255,.5)', 'rgba(11,10,16,.50)'),
            ('rgba(245,243,255,.55)', 'rgba(11,10,16,.55)'),
            ('rgba(245,243,255,.3)', 'rgba(11,10,16,.30)'),
            ('rgba(155,138,255,.55)', 'rgba(123,99,255,.55)'),
            ('rgba(155,138,255,.075)', 'rgba(123,99,255,.06)'),
            ('rgba(0,0,0,.55)', 'rgba(255,255,255,.85)'),
            ('rgba(0,0,0,.6)', 'rgba(255,255,255,.85)'),
            # texto e fundos sólidos
            ('#F5F3FF', '#0B0A10'),
            ('background:#000000', 'background:#FFFFFF'),
            ('background:#000', 'background:#FFF'),
            ('color:#C9C0FF', 'color:#4B3C9C'),
            ('#5B4FA8', '#B9B0E8'),                  # barra secundária do ranking
            ('rgba(245,243,255,.80)', 'rgba(11,10,16,.78)'),
            ('rgba(245,243,255,.62)', 'rgba(11,10,16,.62)'),
            ('rgba(245,243,255,.42)', 'rgba(11,10,16,.45)'),
            ('rgba(245,243,255,.35)', 'rgba(11,10,16,.40)'),
            ('rgba(245,243,255,.32)', 'rgba(11,10,16,.38)'),
            ('rgba(255,255,255,.06)', 'rgba(11,10,16,.06)'),
            ('rgba(255,255,255,.09)', 'rgba(11,10,16,.09)'),
            ('rgba(255,255,255,.05)', 'rgba(11,10,16,.05)'),
            ('rgba(11,10,16,.22)', 'rgba(11,10,16,.30)'),   # silhuetas da proporção
            ('rgba(11,10,16,.42)', 'rgba(11,10,16,.55)'),
            ('background:#12101C', 'background:#FFFFFF'),
            ('rgba(155,138,255,.45)', 'rgba(11,10,16,.14)'),
            ('box-shadow:0 4px 18px rgba(0,0,0,.5)', 'box-shadow:0 4px 16px rgba(11,10,16,.08)'),
            ('fill="#FFFFFF"', 'fill="#0B0A10"'), ('fill="#fff"', 'fill="#0B0A10"'),
            ('fill="#DAFF8D"', 'fill="#568000"'),
            ('stroke="#000"', 'stroke="#FFF"'),
            ('color:#FFFFFF', 'color:#0B0A10'),
            # semântica: tom puro → tom escurecido
            (BOMG, BOM), (ANDAMENTOG, ANDAMENTO), (ALERTAG, ALERTA),
            (RUIMG, RUIM), (CRITICOG, CRITICO), (NULOG, NULO),
            (CYANG, CYAN), (PINKG, PINK), (LAV, V),
        ]
    else:
        pares = [
            ('class="card light"', 'class="card dark"'),
            ('rgba(0,0,0,.10)', 'rgba(255,255,255,.14)'),
            ('rgba(0,0,0,.09)', 'rgba(255,255,255,.12)'),
            ('rgba(0,0,0,.08)', 'rgba(255,255,255,.11)'),
            ('rgba(0,0,0,.07)', 'rgba(255,255,255,.10)'),
            ('rgba(0,0,0,.06)', 'rgba(255,255,255,.09)'),
            ('rgba(0,0,0,.045)', 'rgba(255,255,255,.07)'),
            ('rgba(11,10,16,.16)', 'rgba(255,255,255,.20)'),
            ('rgba(11,10,16,.13)', 'rgba(255,255,255,.16)'),
            ('rgba(11,10,16,.12)', 'rgba(255,255,255,.15)'),
            ('rgba(11,10,16,.10)', 'rgba(255,255,255,.12)'),
            ('rgba(11,10,16,.07)', 'rgba(255,255,255,.10)'),
            ('rgba(11,10,16,.35)', 'rgba(255,255,255,.40)'),
            ('rgba(11,10,16,.42)', 'rgba(255,255,255,.45)'),
            ('rgba(11,10,16,.45)', 'rgba(255,255,255,.48)'),
            ('rgba(11,10,16,.18)', 'rgba(255,255,255,.20)'),
            ('rgba(11,10,16,.22)', 'rgba(255,255,255,.24)'),
            ('rgba(11,10,16,.25)', 'rgba(255,255,255,.28)'),
            ('background:#fff', 'background:#12101C'),
            ('background:#FFFFFF', 'background:#12101C'),
            ('background:#FFF', 'background:#12101C'),
            ('background:#F7F5FF', 'background:rgba(123,99,255,.16)'),
            ('background:#FAF9FF', 'background:rgba(123,99,255,.10)'),
            ('background:#FFF9FC', 'background:rgba(255,64,64,.07)'),
            ('background:#FFF7F7', 'background:rgba(255,64,64,.07)'),
            ('background:#F7FFFB', 'background:rgba(91,252,175,.07)'),
            ('stroke="#0B0A10"', 'stroke="#F5F3FF"'),
            ('fill="#0B0A10"', 'fill="#F5F3FF"'),
            # texto escrito explicitamente em cor escura precisa clarear,
            # senão some no fundo novo — foi o bug do bloco "sistema"
            ('color:#111', 'color:#F5F3FF'),
            ('color:#0B0A10', 'color:#F5F3FF'),
            ('color:#0F0C1F', 'color:#F5F3FF'),
            ('color:#141210', 'color:#F5F3FF'),
            ('color:#4B3C9C', 'color:#C9C0FF'),   # chip roxo escuro → lavanda clara
            ('#B9B0E8', '#5B4FA8'),
            ('rgba(11,10,16,.22)', 'rgba(245,243,255,.30)'),  # silhueta clara
            ('rgba(11,10,16,.42)', 'rgba(245,243,255,.52)'),
            ('rgba(11,10,16,.78)', 'rgba(245,243,255,.80)'),
            ('background:#FAF9FF', 'background:#12101C'),
            ('#6B6580', '#C9C4E8'),               # rótulo de aresta
            ('stroke="#E4E0F2"', 'stroke="rgba(155,138,255,.45)"'),
            ('fill="#FFF"', 'fill="#12101C"'),    # pílula de rótulo em diagrama
            ('fill="#FFFFFF" stroke="#000"', 'fill="#12101C" stroke="#F5F3FF"'),
            ('#8F7BFF', '#9B8AFF'), ('#C9C4E8', '#5B5185'),
            ('rgba(11,10,16,.13)', 'rgba(245,243,255,.16)'),
            ('rgba(11,10,16,.30)', 'rgba(245,243,255,.32)'),
            # formas curtas: CSS aceita .3 e .30, e sem par explícito o texto
            # fica preto sobre preto no tema escuro
            ('rgba(11,10,16,.3)', 'rgba(245,243,255,.32)'),
            ('rgba(11,10,16,.32)', 'rgba(245,243,255,.34)'),
            ('rgba(11,10,16,.5)', 'rgba(245,243,255,.5)'),
            ('rgba(11,10,16,.68)', 'rgba(245,243,255,.66)'),
            ('rgba(11,10,16,.72)', 'rgba(245,243,255,.70)'),
            ('rgba(11,10,16,.55)', 'rgba(245,243,255,.55)'),
            ('rgba(11,10,16,.62)', 'rgba(245,243,255,.62)'),
            ('rgba(11,10,16,.70)', 'rgba(245,243,255,.68)'),
            ('rgba(11,10,16,.16)', 'rgba(245,243,255,.18)'),
            ('rgba(11,10,16,.20)', 'rgba(245,243,255,.22)'),
            ('rgba(11,10,16,.05)', 'rgba(245,243,255,.06)'),
            ('rgba(11,10,16,.03)', 'rgba(245,243,255,.04)'),
            ('box-shadow:0 4px 16px rgba(11,10,16,.08)', 'box-shadow:0 4px 18px rgba(0,0,0,.5)'),
            ('box-shadow:0 6px 20px rgba(11,10,16,.10)', 'box-shadow:0 6px 22px rgba(0,0,0,.55)'),
            ('box-shadow:0 4px 14px rgba(11,10,16,.07)', 'box-shadow:0 4px 16px rgba(0,0,0,.5)'),
            ('fill="#DAFF8D"', 'fill="#DAFF8D"'),
            (BOM, BOMG), (ANDAMENTO, ANDAMENTOG), (ALERTA, ALERTAG),
            (RUIM, RUIMG), (CRITICO, CRITICOG), (NULO, NULOG),
            (CYAN, CYANG), (PINK, PINKG),
        ]

    for de, para in pares:
        # Uma cor hex curta é prefixo da longa: trocar 'background:#000' por
        # 'background:#FFF' transformaria '#000000' em '#FFF000' (amarelo).
        # Quando o padrão termina em hex, exige-se que o original acabe ali.
        if re.search(r"#[0-9A-Fa-f]{3,6}$", de):
            # lambda para o texto de troca entrar literal, sem \g nem \1
            html = re.sub(re.escape(de) + r"(?![0-9A-Fa-f])", lambda _m, p=para: p, html)
        else:
            html = html.replace(de, para)
    return html


def render(pecas, nome_saida: str, out_dir: str = ".", export_png: bool = True):
    """Monta o HTML e (opcionalmente) exporta um PNG 1080×1350 por peça.

    Retorna a lista de caminhos gerados. O PNG é recortado do screenshot da
    página inteira — por isso a geometria (padding 40, gap 48) precisa bater
    com o CSS acima.
    """
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    html_path = out / f"{nome_saida}.html"
    html = (f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head>"
            f"<body>{''.join(pecas)}</body></html>")
    html_path.write_text(html, encoding="utf-8")
    if not export_png:
        return [html_path]

    n = len(pecas)
    altura = 40 * 2 + n * 1350 + (n - 1) * 48
    shot = out / f"_{nome_saida}_full.png"
    if not Path(CHROME).exists():
        raise FileNotFoundError(f"Chrome não encontrado em {CHROME}. Ajuste a constante CHROME.")
    r = subprocess.run([CHROME, "--headless", "--disable-gpu", "--virtual-time-budget=3000",
                        f"--screenshot={shot}", f"--window-size=1160,{altura}", "--hide-scrollbars",
                        f"file://{html_path.resolve()}"],
                       capture_output=True, check=False)
    # O Chrome headless costuma sair 0 mesmo falhando — o que vale é o arquivo existir.
    if not shot.exists():
        raise RuntimeError(
            f"Chrome não gerou o screenshot (exit {r.returncode}).\n"
            f"stderr: {r.stderr.decode(errors='replace')[-600:]}\n"
            f"O HTML está em {html_path} — abra no navegador para investigar.")
    try:
        from PIL import Image
    except ImportError:
        print("Pillow não instalado — só o HTML foi gerado. `pip3 install Pillow` para exportar PNG.")
        return [html_path]

    im = Image.open(shot)
    saidas = [html_path]
    for i in range(n):
        y = 40 + i * (1350 + 48)
        p = out / (f"{nome_saida}.png" if n == 1 else f"{nome_saida}_{i+1}.png")
        im.crop((40, y, 40 + 1080, y + 1350)).save(p)
        saidas.append(p)
    shot.unlink(missing_ok=True)
    return saidas


if __name__ == "__main__":
    print(f"{len(GEOM)} ícones disponíveis:\n")
    nomes = sorted(GEOM)
    for i in range(0, len(nomes), 5):
        print("  " + "  ".join(f"{n:<22}" for n in nomes[i:i+5]))
