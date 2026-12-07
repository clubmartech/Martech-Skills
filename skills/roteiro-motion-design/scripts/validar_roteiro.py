#!/usr/bin/env python3
"""Valida um roteiro de motion design em tabela Markdown de 3 colunas.

Uso:
    python3 validar_roteiro.py roteiro.md
    cat roteiro.md | python3 validar_roteiro.py -

Aceita a resposta inteira (linha de tese, tabela, ficha com outras tabelas): valida só a
tabela do roteiro — a primeira cujo cabeçalho começa por "Tempo"; sem ela, a primeira de 3 colunas.

Erro (exit 1): estrutura — colunas, tempo ilegível, buraco/sobreposição de tempo.
Aviso (exit 0): ritmo e direção — bloco fora de 3–5 s, palavras/s, palavras por bloco,
direção vaga, texto na tela longo, excesso de transição grande, transição repetida, fecho fraco.
Bloco sem narração (só música/SFX entre colchetes) não entra na conta de palavras/s.
"""
import re
import sys

sys.dont_write_bytecode = True

PPS_MIN, PPS_MAX = 1.8, 3.0      # palavras por segundo (padrão da skill: 2,5)
MAX_PALAVRAS_BLOCO = 14
MAX_PALAVRAS_TELA = 6
MAX_TRANSICOES_GRANDES = 2
HOOK_FIM_MAX = 4.0               # o 1º bloco termina até aqui
VERBOS = (
    "crava", "bate", "carimba", "quebra", "cai", "desliza", "empurra", "puxa", "varre", "corta",
    "desenha", "preenche", "cresce", "expande", "monta", "conta", "flutua", "respira", "pulsa",
    "orbita", "transforma", "digita", "trava", "estala", "entra", "sai", "wipe", "zoom", "morph",
    "push", "flip", "íris", "iris", "máscara", "mascara", "stagger", "revela", "some", "pisca",
    "gira", "sobe", "desce", "abre", "fecha", "divide", "troca", "pula", "surge", "escurece", "apaga",
)
VERBO_RE = re.compile(r"\b(" + "|".join(re.escape(v) for v in VERBOS) + r")(m|s|ndo|ndo-se|ram|r)?\b", re.I)
VAGOS = ("animação legal", "efeito bonito", "transição legal", "título com animação", "aparece o texto",
         "texto bonito", "algo legal", "caixa colorida", "efeito legal", "animação bonita", "uma animação")
GANCHO_FRACO = r"\s*(ol[áa]|oi|bem[- ]vindo|hoje (vamos|eu vou)|você sabia|voce sabia|neste vídeo|nesse vídeo)"
MAX_BLOCO_ERRO = 6.0             # acima disso o bloco quebra o contrato
GRANDES = ("zoom through", "íris", "iris", "morph", "transição grande")
TRANSICOES = ("flip", "wipe", "íris", "iris", "zoom through", "morph", "push", "corte seco", "divisão", "painéis")
FECHO_FRACO = ("obrigado por assistir", "até a próxima", "é isso", "valeu")
QUOTE = re.compile(r'"([^"]+)"|“([^”]+)”|\'([^\']+)\'')  # pares da esquerda para a direita


def tempo_para_seg(txt):
    """'0:03', '00:03', '3', '3s' -> segundos."""
    t = txt.strip().lower().replace("s", "")
    if ":" in t:
        m, s = t.split(":")[-2:]
        return int(m) * 60 + float(s.replace(",", "."))
    return float(t.replace(",", "."))


def parse_tempo(cel):
    nums = re.split(r"\s*[–—-]\s*|\s+a\s+|\s+até\s+", cel.strip().strip("*`"))
    nums = [n for n in nums if n]
    if len(nums) != 2:
        raise ValueError(f"tempo ilegível: {cel!r} (use 0:00–0:04)")
    return tempo_para_seg(nums[0]), tempo_para_seg(nums[1])


def tabelas(linhas):
    """Separa o texto em tabelas (blocos contíguos de linhas que começam por '|')."""
    todas, atual = [], []
    for ln in linhas + [""]:
        s = ln.strip()
        if s.startswith("|"):
            cels = [c.strip() for c in s.strip("|").split("|")]
            if not all(re.fullmatch(r":?-{2,}:?", c) for c in cels):
                atual.append(cels)
        elif atual:
            todas.append(atual)
            atual = []
    return todas


def escolher(todas):
    for t in todas:
        if t and t[0] and t[0][0].lower().startswith("tempo"):
            return t
    for t in todas:
        if t and len(t[0]) == 3:
            return t
    return todas[0] if todas else []


def palavras(txt):
    txt = re.sub(r"\[[^\]]*\]|\*\*|<br\s*/?>|[`_]", " ", txt)  # [pausa], [música], negrito, br
    return len(re.findall(r"[\wÀ-ÿ%$]+(?:[-'’][\wÀ-ÿ]+)*", txt))


def main():
    src = sys.stdin.read() if len(sys.argv) < 2 or sys.argv[1] == "-" else open(sys.argv[1], encoding="utf-8").read()
    rows = escolher(tabelas(src.splitlines()))
    erros, avisos = [], []
    if len(rows) < 2:
        sys.exit("ERRO: nenhuma tabela Markdown de roteiro encontrada")
    cab, corpo = rows[0], rows[1:]
    if len(cab) != 3:
        erros.append(f"cabeçalho com {len(cab)} colunas (esperado 3: tempo | áudio | direção)")
    prev_fim, tot_pal, tot_seg_fala, blocos, grandes, trans = None, 0, 0.0, [], 0, []
    for i, r in enumerate(corpo, 1):
        if len(r) != 3:
            erros.append(f"linha {i}: {len(r)} colunas (esperado 3)")
            continue
        try:
            ini, fim = parse_tempo(r[0])
        except ValueError as e:
            erros.append(f"linha {i}: {e}")
            continue
        dur = fim - ini
        if dur <= 0:
            erros.append(f"linha {i}: tempo termina antes de começar ({r[0]})")
            continue
        if prev_fim is not None and abs(ini - prev_fim) > 0.01:
            erros.append(f"linha {i}: tempo não contíguo (anterior terminou em {prev_fim:g}s, esta começa em {ini:g}s)")
        prev_fim = fim
        n = palavras(r[1])
        tot_pal += n
        if n:
            tot_seg_fala += dur
        pps = n / dur
        blocos.append((i, ini, fim))
        lo, hi = (2, 5) if i == 1 else (3, 5)
        if dur > MAX_BLOCO_ERRO:
            erros.append(f"linha {i}: bloco de {dur:g}s — o contrato é 3–5 s; divida em blocos")
        elif not lo <= dur <= hi:
            avisos.append(f"linha {i}: bloco de {dur:g}s (alvo {lo}–{hi}s)")
        if n > MAX_PALAVRAS_BLOCO:
            avisos.append(f"linha {i}: {n} palavras (teto {MAX_PALAVRAS_BLOCO}) — corte ou divida o bloco")
        respiro = "[pausa" in r[1].lower() or "respiro" in r[2].lower()
        if n and pps > PPS_MAX:
            avisos.append(f"linha {i}: {pps:.1f} palavras/s (teto {PPS_MAX}; padrão 2,5) — corte palavras")
        elif n and pps < PPS_MIN and not respiro:
            avisos.append(f"linha {i}: {pps:.1f} palavras/s (piso {PPS_MIN}) — encurte o bloco ou marque [pausa] se for respiro")
        if re.search(r"\d+\s*%|\d+[.,]\d+", r[1]) and "exemplo" not in (r[1] + r[2]).lower():
            avisos.append(f"linha {i}: número em algarismo no áudio — escreva por extenso e confira a fonte (ou rotule 'exemplo ilustrativo')")
        if len(re.findall(r"[.!?…]+(?:\s|$)", r[1].strip())) > 2:
            avisos.append(f"linha {i}: mais de 2 frases no áudio — uma frase por mudança visual")
        d = r[2].lower()
        if len(d.split()) < 8:
            avisos.append(f"linha {i}: direção muito curta ({len(d.split())} palavras) — elemento, verbo, easing, saída")
        elif not VERBO_RE.search(d):
            avisos.append(f"linha {i}: direção sem verbo de movimento")
        if any(v in d for v in VAGOS):
            avisos.append(f"linha {i}: direção vaga — troque por instrução executável")
        for m in QUOTE.finditer(r[2]):
            q = next(g for g in m.groups() if g)
            if palavras(q) > MAX_PALAVRAS_TELA:
                avisos.append(f"linha {i}: texto na tela com {palavras(q)} palavras («{q[:40]}») — teto {MAX_PALAVRAS_TELA}; divida em pulsos")
        if any(g in d for g in GRANDES):
            grandes += 1
        t = next((x for x in TRANSICOES if x in d), None)
        trans.append(t)
        if i == 1 and re.match(GANCHO_FRACO, r[1].lower()):
            avisos.append("linha 1: gancho com saudação ou 'você sabia' — reescreva com a afirmação específica")
    for k in range(2, len(trans)):
        if trans[k] and trans[k] == trans[k - 1] == trans[k - 2]:
            avisos.append(f"linhas {k - 1}–{k + 1}: mesma transição ({trans[k]}) 3 vezes seguidas — varie")
    if grandes > MAX_TRANSICOES_GRANDES:
        avisos.append(f"{grandes} transições grandes (zoom through, íris, morph) — use no máximo {MAX_TRANSICOES_GRANDES}; o resto achata o clímax")
    if corpo and len(corpo[-1]) == 3 and any(f in corpo[-1][1].lower() for f in FECHO_FRACO):
        avisos.append("último bloco fecha com despedida — termine com ação ou com a frase que reabre o gancho")
    if blocos:
        if blocos[0][2] > HOOK_FIM_MAX:
            avisos.append(f"gancho termina em {blocos[0][2]:g}s (alvo ≤ {HOOK_FIM_MAX:g}s)")
        total = blocos[-1][2]
        media = f"{tot_pal / tot_seg_fala:.2f} palavras/s nos blocos com fala" if tot_seg_fala else "sem narração"
        print(f"{len(blocos)} blocos · {total:g}s · {tot_pal} palavras · {media}")
    for e in erros:
        print("ERRO:", e)
    for a in avisos:
        print("aviso:", a)
    if not erros and not avisos:
        print("ok: estrutura e ritmo dentro do padrão")
    sys.exit(1 if erros else 0)


if __name__ == "__main__":
    main()
