"""Página da Ignite no LinkedIn · semana 04 a 15/01/2027 (linguagem criador, só logo, sem avatar)."""
from kit import *
X5 = """
.lc{display:block}
.chk{font-family:"IT";font-size:26px}
.chk div{display:flex;align-items:center;gap:14px;padding:10px 0;border-bottom:1.5px solid #F1EFEA}
.chk div:last-child{border:0}
.chk i{width:30px;height:30px;border-radius:8px;border:3px solid #141518;flex:none;position:relative}
.chk i.v{background:#D9480F;border-color:#D9480F}
.chk i.v:after{content:"";position:absolute;left:8px;top:2px;width:8px;height:15px;border:solid #fff;border-width:0 4px 4px 0;transform:rotate(45deg)}
.chk small{margin-left:auto;font-family:"MO";font-size:15px;color:#6B6E73;letter-spacing:.06em;text-transform:uppercase}
.rc{font-family:"IT";width:420px}
.rc .big2{font-family:"ID";font-weight:700;font-size:60px;letter-spacing:-.04em;line-height:1}
.rc .ln{display:flex;justify-content:space-between;align-items:baseline;padding:10px 0;border-bottom:1.5px solid #F1EFEA;font-size:24px}
.rc .ln:last-child{border:0}
.rc .ln b{font-family:"ID";font-weight:700;font-size:40px;letter-spacing:-.03em}
.rc .ln b.o{color:#D9480F}
.ex{font-family:"IT";font-size:24px}
.ex div{display:flex;gap:12px;align-items:flex-start;padding:9px 0}
.ex em{font-style:normal;font-family:"MO";font-size:15px;letter-spacing:.06em;text-transform:uppercase;border-radius:6px;padding:4px 8px;flex:none;margin-top:3px}
.ex em.s{background:#23764A;color:#fff}.ex em.n{background:#141518;color:#fff}.ex em.x{background:#D9480F;color:#fff}
.nb{display:inline-grid;place-items:center;width:40px;height:40px;border-radius:50%;background:#141518;color:#fff;font-family:"ID";font-weight:700;font-size:22px;flex:none}
.nb.o{background:#D9480F}
"""
def P5(body, cls="fr"): return P(body, X2 + X3 + X4 + X5, cls)
