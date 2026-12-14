#!/bin/bash
# Renderiza as peças da semana. Uso: bash build.sh (a partir de 2026-12-14/fontes)
set -e
S=../../sistema; H=html; O=..
python3 semana.py
for p in p_natal p_nomes p_painel; do python3 $S/render.py png $H/$p.html $O/$p.png; done
python3 $S/render.py png $H/art_capa.html $O/art_capa.png 1920 1080
python3 $S/carrossel.py $O/cg_google-ads-29-janeiro.pdf $H/cg_0*.html
python3 $S/carrossel.py $O/cmd_internet-passou-a-tv.pdf $H/cmd_0*.html  # substituiu o carrossel CMais em 14/12 (sem cases)
