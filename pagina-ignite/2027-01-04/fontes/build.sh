#!/bin/bash
# Página da Ignite no LinkedIn, 04 a 15/01/2027. Uso: bash build.sh (a partir de fontes/)
set -e
S=../../../sistema; H=html; O=..
python3 semana.py && python3 textos.py
for p in p_recesso p_formulario p_whatsapp p_ia p_gasta; do python3 $S/render.py png $H/$p.html $O/$p.png; done
JQ=90 python3 $S/carrossel.py $O/pm_primeiro-mes-de-uma-conta.pdf $H/pm_0*.html
