#!/usr/bin/env bash
# Gera o PDF do livro em livro/python-pratico.pdf (usado pelo CI).
#
# 1. corrige o exportador LaTeX do MyST (código sem escape; ver corrigir_myst_tex.py);
# 2. gera o PDF com o modelo livro/latex (prefácio e capítulos; os cadernos
#    ficam só no site).
set -euo pipefail
python ferramentas/corrigir_myst_tex.py
jupyter book build --pdf
