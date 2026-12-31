"""Peças da semana 28/12/2026 a 01/01/2027 · LinkedIn pessoal do Cristiano (linguagem 'criador').
Uso: python3 semana.py  (gera html/ ao lado; render feito por build.sh)"""
import sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "sistema"))
from criador import *

AV = (ROOT / "avatar" / "avatar.png").as_uri()
OUT = pathlib.Path(__file__).resolve().parent / "html"; OUT.mkdir(exist_ok=True)
def w(n, h): (OUT / f"{n}.html").write_text(h)
def av(x, y, s=170, rot=6): return f'<img class="ab" src="{AV}" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;transform:rotate({rot}deg);filter:drop-shadow(0 14px 12px rgba(20,21,24,.35))">'
def big(t, top, size, color=INK, left=60): return f'<div class="big" data-protegido style="top:{top}px;left:{left}px;font-size:{size}px;color:{color}">{t}</div>'
def sub(t, top, size=54, extra=""): return f'<div class="sub" style="top:{top}px;font-size:{size}px;{extra}">{t}</div>'
def org(h): return f'<div class="org" style="height:{h}px"></div>'
def card(html, x, y, rot, wd): return f'<div class="tc" style="left:{x}px;top:{y}px;width:{wd}px;transform:rotate({rot}deg)">{html}</div>'
def ab(html, x, y, rot=0, scale=1): return f'<div class="ab" style="left:{x}px;top:{y}px;transform:rotate({rot}deg) scale({scale});transform-origin:0 0">{html}</div>'
def ft(t, bottom=34): return f'<div class="foot" data-fino style="bottom:{bottom}px">{t}</div>'
def nxt(): return '<div class="nx">arrasta →</div>'
def phone_(inner, x, y, rot, sc, time="9:41"):
    return ab(f'<div class="ph" style="position:relative"><div class="ps"><div class="pst"><b>{time}</b><span class="pisl"></span><span class="pic"><i></i><i></i><i></i><i></i><u></u></span></div>{inner}</div></div>', x, y, rot, sc)

X = """
.foot{font-size:20px;color:rgba(20,21,24,.82)}
.o .foot{color:rgba(20,21,24,.85)}
.pn{background:#fff;border-radius:24px;padding:22px 26px;box-shadow:0 2px 0 rgba(20,21,24,.08),0 26px 30px -16px rgba(20,21,24,.5);font-family:"IT";color:#141518}
.pn .hd{display:flex;justify-content:space-between;align-items:center;font-family:"MO";font-size:17px;letter-spacing:.08em;text-transform:uppercase;color:#6B6E73;margin-bottom:14px;gap:20px}
.tb{width:100%;border-collapse:collapse;font-family:"IT";font-size:25px}
.tb th{font-family:"MO";font-weight:400;font-size:16px;letter-spacing:.08em;text-transform:uppercase;color:#6B6E73;text-align:left;padding:8px 6px;border-bottom:1.5px solid #ECEAE5}
.tb td{padding:12px 6px;border-bottom:1.5px solid #F1EFEA}.tb tr:last-child td{border:0}
.mt{display:inline-block;font-family:"MO";font-size:18px;font-weight:500;padding:3px 10px;border-radius:6px;background:#141518;color:#fff}
.mt.a{background:#D9480F}.mt.g{background:#E7E4DD;color:#55585D}
.new{display:inline-block;font-family:"MO";font-size:14px;font-weight:500;letter-spacing:.08em;background:#D9480F;color:#fff;border-radius:6px;padding:2px 8px;margin-left:8px;vertical-align:4px}
/* tiles */
.kp{display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px}
.kp div{background:#F6F5F2;border-radius:16px;padding:14px 16px;position:relative}
.kp div.on{background:#FFF1EA;box-shadow:0 0 0 2.5px #D9480F inset}
.kp small{display:block;font-family:"MO";font-size:15px;letter-spacing:.06em;text-transform:uppercase;color:#6B6E73}
.kp b{display:block;font-family:"ID";font-weight:700;font-size:42px;letter-spacing:-.03em;margin-top:4px}
/* faixas */
.bk{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin-top:6px}
.bk div{height:120px;border-radius:12px;background:#ECEAE5;display:flex;align-items:flex-end;justify-content:center;padding-bottom:10px;font-family:"MO";font-size:17px;color:#55585D}
.bk div.on{background:#D9480F;color:#fff;font-weight:500}
/* tela de busca */
.sc{height:calc(100% - 40px);background:#fff;display:flex;flex-direction:column;font-size:11px;line-height:1.3}
.sbar{margin:8px 10px 6px;border-radius:20px;background:#F1F2F4;padding:8px 12px;font-size:11.5px;display:flex;gap:8px;align-items:center}
.sbar i{width:10px;height:10px;border:2px solid #6B7280;border-radius:50%;flex:none}
.aio{margin:4px 10px;border-radius:14px;background:linear-gradient(#FFF6F1,#FFF6F1);border:1.5px solid #F2C8B4;padding:9px 10px}
.aio .t{font-size:9.5px;font-weight:600;color:#C2410C;letter-spacing:.03em;text-transform:uppercase;margin-bottom:5px}
.aio p{font-size:10.5px;color:#374151;margin-bottom:5px}
.aio .ln{display:flex;gap:6px;align-items:center;background:#fff;border-radius:9px;padding:5px 7px;margin-top:5px;font-size:9.5px;border:1px solid #F1E2DA}
.aio .ln i{width:16px;height:16px;border-radius:5px;background:#141518;flex:none}
.res{margin:6px 12px;padding-bottom:7px;border-bottom:1px solid #F1F2F4}
.res span{color:#6B7280;font-size:9px}.res b{display:block;color:#1A3FA8;font-size:12px;font-weight:600;margin:1px 0}.res p{color:#4B5563;font-size:9.5px}
.res .ad{font-weight:700;color:#141518;font-size:9px;margin-right:4px}
.cur{position:absolute;width:26px;height:26px}
/* chat */
.chat{padding:8px 10px;display:flex;flex-direction:column;gap:7px}
.chat .u{align-self:flex-end;background:#141518;color:#fff;border-radius:14px 14px 4px 14px;padding:7px 10px;font-size:11px;max-width:80%}
.chat .a{align-self:flex-start;background:#F1F2F4;border-radius:14px 14px 14px 4px;padding:8px 10px;font-size:10.5px;max-width:92%;color:#1F2937}
.chat .a b{display:block;font-size:10px;color:#6B7280;font-weight:600;margin-bottom:3px}
.chat .a .r{display:flex;justify-content:space-between;border-top:1px solid #E2E4E8;padding-top:4px;margin-top:4px;font-size:10px}
.chat .a .r em{font-style:normal;font-weight:600;color:#23764A}
/* anúncio no celular */
.adv{margin:8px 10px;border-radius:14px;background:#fff;border:1px solid #ECEEF1;overflow:hidden}
.adv .hdr{display:flex;align-items:center;gap:7px;padding:7px 9px;font-size:10.5px;font-weight:600}
.adv .hdr i{width:20px;height:20px;border-radius:50%;background:#D9480F;flex:none}
.adv .hdr span{color:#6B7280;font-weight:400;font-size:9px;display:block}
.adv .img{height:210px;background:#E9E5DD;position:relative;display:grid;place-items:center}
.adv .bt{position:absolute;width:62px;height:150px;border-radius:18px 18px 12px 12px;background:#141518;bottom:26px;left:50%;transform:translateX(-50%)}
.adv .bt:before{content:"";position:absolute;left:14px;right:14px;top:-16px;height:20px;border-radius:6px 6px 0 0;background:#D9480F}
.adv .cap{padding:7px 9px;font-size:10.5px}.adv .cta{display:flex;justify-content:space-between;align-items:center;padding:7px 9px;background:#F6F5F2;font-size:10px;font-weight:600}
.adv .cta u{text-decoration:none;background:#141518;color:#fff;border-radius:6px;padding:3px 8px}
/* calendario */
.cal{display:grid;grid-template-columns:repeat(7,1fr);gap:8px}
.cal span{font-family:"MO";font-size:15px;color:#6B6E73;text-align:center}
.cal div{height:58px;border-radius:10px;background:#F6F5F2;font-family:"ID";font-weight:600;font-size:22px;padding:6px 8px;color:#55585D}
.cal div.p{background:#D9480F;color:#fff}.cal div.x{background:#141518;color:#fff}.cal div.e{background:transparent}
/* checklist */
.ck>div:not(.hd){display:grid;grid-template-columns:48px 1fr auto;align-items:center;padding:12px 0;border-bottom:1.5px solid #ECEAE5;font-family:"ID";font-weight:600;font-size:29px;letter-spacing:-.02em}
.ck>div:last-child{border:0}.ck>div:not(.hd)>span{width:34px;height:34px;border-radius:8px;border:2.5px solid #141518;display:grid;place-items:center;font-size:20px}
.ck>div:not(.hd)>span.y{background:#D9480F;border-color:#D9480F;color:#fff}
.ck em{font-style:normal;font-family:"MO";font-size:16px;color:#6B6E73;font-weight:400}
/* toggles */
.tg{display:flex;justify-content:space-between;align-items:center;padding:13px 0;border-bottom:1.5px solid #ECEAE5;font-family:"ID";font-weight:600;font-size:28px;letter-spacing:-.02em}
.tg:last-child{border:0}.tg small{display:block;font-family:"MO";font-weight:400;font-size:15px;letter-spacing:.06em;color:#6B6E73;text-transform:uppercase}
.sw{width:74px;height:42px;border-radius:21px;background:#D6D3CC;position:relative;flex:none}
.sw:after{content:"";position:absolute;left:4px;top:4px;width:34px;height:34px;border-radius:50%;background:#fff;box-shadow:0 2px 4px rgba(0,0,0,.25)}
.sw.on{background:#D9480F}.sw.on:after{left:auto;right:4px}
/* fluxo */
.fl{display:flex;align-items:center;gap:14px}
.fl .bx{background:#fff;border-radius:20px;padding:18px 22px;box-shadow:0 22px 26px -14px rgba(20,21,24,.45);font-family:"ID";font-weight:700;font-size:34px;letter-spacing:-.02em;text-align:center;min-width:220px}
.fl .bx.on{background:#141518;color:#fff}
.fl .bx small{display:block;font-family:"MO";font-weight:400;font-size:15px;letter-spacing:.06em;color:#6B6E73;text-transform:uppercase;margin-top:4px}
.fl .bx.on small{color:#FF9A6B}
.fl .ar{font-family:"HW";font-size:60px;color:#141518}
/* mapa */
.map{width:520px;height:440px;border-radius:24px;background:#E9EEF0;position:relative;overflow:hidden;box-shadow:0 26px 30px -16px rgba(20,21,24,.5)}
.map .rd{position:absolute;background:#fff}
.map .ci{position:absolute;left:150px;top:110px;width:220px;height:220px;border-radius:50%;background:rgba(217,72,15,.18);border:3px dashed #D9480F}
.map .pin{position:absolute;left:246px;top:190px;width:28px;height:28px;border-radius:50% 50% 50% 0;background:#141518;transform:rotate(-45deg)}
.map .lb{position:absolute;left:20px;bottom:18px;font-family:"MO";font-size:16px;background:#fff;border-radius:8px;padding:5px 10px}
/* agenda */
.ag{padding:8px 10px}
.ag .d{font-size:10px;color:#6B7280;margin:2px 0 6px;font-weight:600;letter-spacing:.04em;text-transform:uppercase}
.ag .sl{display:flex;gap:8px;align-items:center;border-radius:10px;padding:7px 8px;margin-bottom:5px;background:#F3F4F6;font-size:10.5px}
.ag .sl b{font-size:10px;width:34px;color:#4B5563}
.ag .sl.on{background:#FFF1EA;border-left:4px solid #D9480F}
.ag .sl.on em{font-style:normal;margin-left:auto;font-size:9px;font-weight:700;color:#C2410C}
"""
def P(body, extra="", cls="fr"): return page(body, X + extra, cls)

CURSOR = '<svg viewBox="0 0 24 24" width="38" height="38"><path d="M4 2l15 9-6.5 1.5L16 20l-3 1.5-3.5-7.5L4 18z" fill="#141518" stroke="#fff" stroke-width="1.5"/></svg>'
