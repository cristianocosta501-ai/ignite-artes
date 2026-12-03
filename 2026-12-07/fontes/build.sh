#!/bin/bash
# Renderiza as peças da semana. Uso: bash build.sh (a partir de 2026-12-07/fontes)
set -e
S=../../sistema; H=html; O=..
python3 semana.py
for p in p_devolucao p_criativo p_janeiro; do python3 $S/render.py png $H/$p.html $O/$p.png; done
python3 $S/render.py png $H/art_capa.html $O/art_capa.png 1920 1080
python3 $S/carrossel.py $O/csc_search-console-clique-da-ia.pdf $H/csc_0*.html
python3 $S/carrossel.py $O/cang_angiclin-49-marcacoes.pdf $H/cang_0*.html
