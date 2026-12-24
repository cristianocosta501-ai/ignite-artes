#!/bin/bash
# Renderiza as peças da semana. Uso: bash build.sh (a partir de 2026-12-28/fontes)
set -e
S=../../sistema; H=html; O=..
python3 semana.py
for p in p_numeros p_verba p_raiox; do python3 $S/render.py png $H/$p.html $O/$p.png; done
python3 $S/render.py png $H/art_capa.html $O/art_capa.png 1920 1080
python3 $S/carrossel.py $O/gat_o-trafego-caiu-ou-a-procura.pdf $H/gat_0*.html
python3 $S/carrossel.py $O/cms_conversa-vira-sinal.pdf $H/cms_0*.html
python3 $S/motion.py $H/p_verba.html $O/p_verba_motion.mp4 14
