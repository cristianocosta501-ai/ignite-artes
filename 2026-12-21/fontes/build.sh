#!/bin/bash
# Renderiza as peças da semana. Uso: bash build.sh (a partir de 2026-12-21/fontes)
set -e
S=../../sistema; H=html; O=..
python3 semana.py
for p in p_varejo p_retro p_pagina; do python3 $S/render.py png $H/$p.html $O/$p.png; done
python3 $S/render.py png $H/art_capa.html $O/art_capa.png 1920 1080
python3 $S/carrossel.py $O/cia_anuncio-na-resposta-da-ia.pdf $H/cia_0*.html
python3 $S/carrossel.py $O/ccd_cide-digital-5.pdf $H/ccd_0*.html
python3 $S/motion.py $H/p_retro.html $O/p_retro_motion.mp4 14
