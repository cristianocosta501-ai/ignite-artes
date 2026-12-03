"""Post de 04/12/2026 refeito sem a marca (MP 1.394/2026 proíbe publicidade de apostas).
Uso: python3 ajuste_0412.py  -> html/p_operacao.html"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "2026-12-07" / "fontes"))
import importlib.util
spec = importlib.util.spec_from_file_location("sem", ROOT / "2026-12-07" / "fontes" / "semana.py")
OUT = pathlib.Path(__file__).resolve().parent / "html"; OUT.mkdir(exist_ok=True)
sem = importlib.util.module_from_spec(spec); spec.loader.exec_module(sem)
from criador import *
P, big, sub, org, card, ab, av, ft = sem.P, sem.big, sem.sub, sem.org, sem.card, sem.ab, sem.av, sem.ft

MIX = '''<div class="pn" style="width:560px"><div class="hd"><span>Mix da operação · CAC por canal</span><span>ilustrativo</span></div>
<div style="font-family:'ID';font-weight:600;font-size:26px">''' + "".join(
 f'<div style="display:flex;align-items:center;gap:14px;padding:9px 0;border-bottom:1.5px solid #ECEAE5"><span style="width:150px">{n}</span><div style="flex:1;height:22px;border-radius:6px;background:#ECEAE5;position:relative"><i style="position:absolute;left:0;top:0;bottom:0;width:{w}%;border-radius:6px;background:{c}"></i></div></div>'
 for n, w, c in [("Programática", 62, "#141518"), ("Meta", 78, "#D9480F"), ("Google", 70, "#D9480F"), ("Kwai", 48, "#141518"), ("X", 34, "#141518")]) + '</div></div>'
b = f"""{org(470)}{chip("Experiência · escala com CAC")}{logo()}
{big("Não<br>entregava", 150, 140)}{big("R$ 30 mi", 410, 140, OR)}{av(830, 400, 170, 6)}
{sub("em resultado de mídia, com CAC de R$ 69.", 580, 36)}
{ab(MIX, 50, 650, -2)}
{tag("parceiros: +R$ 5 mi", "w", 640, 660, 3, 36)}{tag("CAC ~R$ 80", "k", 690, 750, -3, 36)}
{card('<div><b>CAC no primeiro depósito</b><small>o evento que gera receita</small></div>', 630, 850, 2, 400)}
{blk("nenhum canal sozinho", 1056, 60, -1.5, 52)}{blk("segura a <em>escala</em>", 1126, 76, 1, 52)}
{pill("meça o CAC onde entra receita →", 1204, 66, -2, 34)}
{ft("Operação anterior à MP 1.394/2026 · barras ilustrativas", 28)}"""
(OUT / "p_operacao.html").write_text(P(b))
print("ok")
