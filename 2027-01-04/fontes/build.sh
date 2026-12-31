#!/bin/bash
# Renderiza as peças da semana. Uso: bash build.sh (a partir de 2027-01-04/fontes)
set -e
S=../../sistema; H=html; O=..
python3 semana.py
for p in p_pedidos p_termos p_mesa; do python3 $S/render.py png $H/$p.html $O/$p.png; done
python3 $S/render.py png $H/art_capa.html $O/art_capa.png 1920 1080
python3 $S/carrossel.py $O/gem_a-ia-ja-mexe-na-verba.pdf $H/gem_0*.html
python3 $S/carrossel.py $O/yt_comprou-no-anuncio.pdf $H/yt_0*.html
python3 $S/motion.py $H/p_termos.html $O/p_termos_motion.mp4 14
