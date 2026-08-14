#!/usr/bin/env python
"""Compila framework_proposta_nvda.md -> .tex -> .pdf com pdflatex (MiKTeX).

Conversor focado no subconjunto de Markdown usado no documento: títulos (#, ##),
parágrafos, **negrito**, *itálico*, listas (-, 1.), tabelas (| ... |), citações (>) e
regras horizontais (---). Sem dependências externas além de um motor LaTeX no PATH.

Uso:  python build_pdf.py
"""
import re, shutil, subprocess, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
MD = BASE/"framework_proposta_nvda.md"
TEX = BASE/"framework_proposta_nvda.tex"
PDF = BASE/"framework_proposta_nvda.pdf"

UNI = {"−": "-", "–": "--", "—": "---", "≥": r"$\geq$",
       "≤": r"$\leq$", "→": r"$\rightarrow$", "×": r"$\times$",
       "·": r"$\cdot$", "≈": r"$\approx$", "∞": r"$\infty$",
       "…": r"\dots{}", "‑": "-", " ": "~", "’": "'",
       "“": "``", "”": "''"}
SPECIAL = [("\\", r"\textbackslash "), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"),
           ("#", r"\#"), ("_", r"\_"), ("{", r"\{"), ("}", r"\}"),
           ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}")]


def esc(text):
    """Escapa specials de LaTeX e mapeia Unicode; preserva os marcadores ** * de Markdown."""
    for a, b in SPECIAL:
        text = text.replace(a, b)
    for a, b in UNI.items():
        text = text.replace(a, b)
    return text


def inline(text):
    """esc() + **negrito** + *itálico* -> comandos LaTeX."""
    text = esc(text)
    text = re.sub(r"\*\*([^*]+?)\*\*", r"\\textbf{\1}", text)
    text = re.sub(r"\*([^*]+?)\*", r"\\textit{\1}", text)
    return text


def col_spec(n):
    return "l" + " Y"*(n-1) if n > 1 else "Y"


def emit_table(rows):
    header, body = rows[0], rows[2:]        # rows[1] é o separador |---|
    n = len(header)
    out = [r"\begin{center}", r"\small",
           r"\begin{tabularx}{\linewidth}{" + col_spec(n) + "}", r"\toprule",
           " & ".join(r"\textbf{" + inline(c) + "}" for c in header) + r" \\", r"\midrule"]
    for r in body:
        cells = (r + [""]*n)[:n]
        out.append(" & ".join(inline(c) for c in cells) + r" \\")
    out += [r"\bottomrule", r"\end{tabularx}", r"\end{center}", ""]
    return out


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def is_sep(line):
    return bool(re.fullmatch(r"\s*\|?[\s:|-]+\|?\s*", line)) and "-" in line


UL = re.compile(r"[-*]\s+(.*)")
OL = re.compile(r"\d+\.\s+(.*)")


def _is_block_start(s):
    """True se a linha (stripped) inicia um novo bloco — corta a acumulação de parágrafo."""
    return (s == "" or s == "---" or s.startswith("#") or s.startswith(">")
            or s.startswith("|") or bool(UL.match(s)) or bool(OL.match(s)))


def convert(md):
    lines = md.split("\n")
    out, i, n = [], 0, len(lines)
    while i < n:
        s = lines[i].strip()

        if s == "":
            out.append(""); i += 1; continue

        if s == "---":
            out += [r"\vspace{3pt}\hrule\vspace{5pt}", ""]; i += 1; continue

        m = re.match(r"(#{1,3})\s+(.*)", s)
        if m:
            level, txt = len(m.group(1)), inline(m.group(2))
            if level == 1:
                out += [r"\begin{center}{\LARGE\bfseries " + txt + r"}\end{center}",
                        r"\vspace{2pt}", ""]
            elif level == 2:
                out += ["", r"\section*{" + txt + "}"]
            else:
                out += ["", r"\subsection*{" + txt + "}"]
            i += 1
            continue

        # tabela
        if s.startswith("|") and i+1 < n and is_sep(lines[i+1]):
            block = []
            while i < n and lines[i].strip().startswith("|"):
                block.append(split_row(lines[i])); i += 1
            out += emit_table(block)
            continue

        # citação (bloco > consecutivo, com quebras suaves)
        if s.startswith(">"):
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip()); i += 1
            body = inline(" ".join(x for x in buf if x))
            out += [r"\begin{center}\fcolorbox{black!40}{black!6}{"
                    r"\parbox{\dimexpr\linewidth-2\fboxsep-2\fboxrule}{\small " + body + r"}}"
                    r"\end{center}", ""]
            continue

        # listas (itemize / enumerate) com continuação por indentação/lazy
        if UL.match(s) or OL.match(s):
            kind = "itemize" if UL.match(s) else "enumerate"
            pat = UL if kind == "itemize" else OL
            opt = ("[leftmargin=1.4em,itemsep=1pt,topsep=2pt]" if kind == "itemize"
                   else "[leftmargin=1.6em,itemsep=1pt,topsep=2pt]")
            out.append(r"\begin{%s}%s" % (kind, opt))
            while i < n:
                s2 = lines[i].strip()
                mi = pat.match(s2)
                if not mi:
                    break
                item = mi.group(1); i += 1
                while i < n:                       # junta linhas de continuação
                    c = lines[i].strip()
                    if c == "" or _is_block_start(c):
                        break
                    item += " " + c; i += 1
                out.append(r"\item " + inline(item))
            out += [r"\end{%s}" % kind, ""]
            continue

        # parágrafo: junta linhas suaves até ao próximo bloco
        para = [s]; i += 1
        while i < n and not _is_block_start(lines[i].strip()):
            para.append(lines[i].strip()); i += 1
        out += [inline(" ".join(para)), ""]

    return "\n".join(out)


PRE = r"""\documentclass[11pt,a4paper]{article}
\usepackage[utf8]{inputenc}\usepackage[T1]{fontenc}
\usepackage[top=2cm,bottom=2cm,left=2.2cm,right=2.2cm]{geometry}
\usepackage{amsmath,amssymb,booktabs,array,tabularx}
\usepackage[table]{xcolor}
\usepackage{enumitem}
\usepackage[colorlinks=true,linkcolor=black,urlcolor=blue!45!black]{hyperref}
\newcolumntype{Y}{>{\raggedright\arraybackslash}X}
\setlength{\parindent}{0pt}\setlength{\parskip}{4pt}
\renewcommand{\arraystretch}{1.15}
\begin{document}
"""


def main():
    md = MD.read_text(encoding="utf-8")
    tex = PRE + convert(md) + "\n\\end{document}\n"
    TEX.write_text(tex, encoding="utf-8")
    print(f"escrito {TEX.name} ({len(tex):,} chars)")
    exe = shutil.which("pdflatex") or shutil.which("xelatex")
    if not exe:
        print("Nenhum motor LaTeX no PATH — .tex escrito, compila no Overleaf.")
        return 0
    rr = None
    for _ in range(2):
        rr = subprocess.run([exe, "-interaction=nonstopmode", "-halt-on-error", TEX.name],
                            cwd=str(BASE), capture_output=True, text=True,
                            encoding="utf-8", errors="replace")
    if PDF.exists():
        m = re.search(r"Output written on .*?\((\d+) pages?", rr.stdout or "")
        print(f"compilado {PDF.name} — {m.group(1) if m else '?'} páginas ({Path(exe).stem})")
        for e in ("aux", "log", "out"):
            (BASE/f"{TEX.stem}.{e}").unlink(missing_ok=True)
        return 0
    print("pdflatex falhou. Últimas linhas:")
    print("\n".join((rr.stdout or "").splitlines()[-25:]))
    return 1


if __name__ == "__main__":
    sys.exit(main())
