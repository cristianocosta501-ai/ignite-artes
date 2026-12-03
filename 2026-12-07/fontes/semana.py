"""Peças da semana 07 a 11/12/2026 · LinkedIn pessoal do Cristiano (linguagem 'criador').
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

# =================== 07/12 · Carrossel Search Console (notícia) ===================
NS = "Google · Search Console"; TS = 8
FS = "Fonte: Google Search Central Blog, 01.12.26 · telas e números ilustrativos"
BUSCA = """<div class="sc"><div class="sbar"><i></i>garrafa térmica para trilha</div>
<div class="aio"><div class="t">Resposta de IA</div><p>Para trilha, prefira modelos de 500 ml a 750 ml, com tampa de rosca e parede dupla...</p>
<div class="ln"><i></i><div><b>Loja Exemplo</b><br>Garrafa térmica 750 ml</div></div><div class="ln"><i style="background:#D9480F"></i><div><b>Aura Garrafas</b><br>Guia de tamanhos</div></div></div>
<div class="res"><span>lojaexemplo.com.br</span><b>Garrafas térmicas para trilha</b><p>Parede dupla, 12 h gelada, frete para todo o Brasil...</p></div>
<div class="res"><span>blogdotrekking.com.br</span><b>Como escolher a garrafa certa</b><p>Comparamos 9 modelos em 3 trilhas...</p></div></div>"""

def gsc(sel="cli", w_=880):
    t = {"imp": ("Impressões", "48,2 mil", ""), "cli": ("Cliques", "1.930", '<span class="new">novo</span>'), "ctr": ("CTR médio", "4,0%", '<span class="new">novo</span>')}
    tiles = "".join(f'<div class="{"on" if k != "imp" else ""}"><small>{a}{n}</small><b>{v}</b></div>' for k, (a, v, n) in t.items())
    return f'''<div class="pn" style="width:{w_}px"><div class="hd"><span>Search Console · recursos de IA</span><span>últimos 28 dias</span></div>
<div class="kp">{tiles}</div>
<svg viewBox="0 0 820 170" style="width:100%;margin-top:14px"><polyline points="0,130 70,120 140,126 210,104 280,110 350,92 420,98 490,80 560,86 630,66 700,72 820,52" fill="none" stroke="#C9C6BE" stroke-width="5"/>
<polyline points="0,156 70,150 140,152 210,140 280,146 350,132 420,136 490,122 560,128 630,112 700,116 820,100" fill="none" stroke="#D9480F" stroke-width="6"/>
<text x="0" y="22" font-family="MO" font-size="18" fill="#6B6E73">impressões</text><text x="160" y="22" font-family="MO" font-size="18" fill="#D9480F">cliques</text></svg></div>'''

b = f"""{org(470)}{chip(NS)}{logo()}
{big("O clique<br>da IA", 150, 172)}{av(840, 170, 180, 6)}
{sub("agora aparece no Search Console.", 470, 40)}
{phone_(BUSCA, 700, 520, 6, 1.12)}
{tag("AI Overviews", "w", 62, 580, -3, 38)}{tag("Modo IA", "k", 120, 668, 2, 38)}
{card('<div><b>cliques e CTR médio</b><small>antes, só impressões</small></div><u></u>', 60, 780, -3, 460)}
{blk("dá para ver se a IA", 1040, 60, -1.5)}{blk("tira ou <em>traz</em> clique", 1118, 76, 1)}
{pill("arrasta para ver o que mudou →", 1204, 66, -2, 36)}{dots(1, TS)}"""
w("csc_01", P(b))

b = f"""{chip(NS)}{logo()}
{big("O que<br>mudou", 150, 160)}{sub("Anúncio do Google em 1º de dezembro.", 445, 42)}
{ab(gsc(), 60, 540, -1.5)}
{tag("+ cliques", "o", 700, 210, -4, 40)}{tag("+ CTR médio", "k", 720, 310, 3, 40)}
{blk("antes, o relatório só", 1040, 60, -1.5)}{blk("mostrava <em>impressões</em>", 1118, 76, 1)}
{pill("vale para AI Overviews e Modo IA →", 1204, 66, -2, 36)}{dots(2, TS)}{nxt()}"""
w("csc_02", P(b))

GRUPOS = '''<div class="pn" style="width:900px"><div class="hd"><span>Grupos de consultas · ilustrativo</span><span>sem consulta individual</span></div>
<table class="tb"><tr><th>grupo</th><th>consultas</th><th>tendência</th></tr>
<tr><td>garrafa térmica trilha</td><td>14</td><td><span class="mt a">em alta</span></td></tr>
<tr><td>garrafa térmica preço</td><td>22</td><td><span class="mt">principal</span></td></tr>
<tr><td>como limpar garrafa</td><td>9</td><td><span class="mt g">em queda</span></td></tr>
<tr><td>presente para corredor</td><td>6</td><td><span class="mt a">em alta</span></td></tr></table></div>'''
b = f"""{org(430)}{chip(NS)}{logo()}
{big("Sem<br>consulta", 150, 160)}{sub("uma a uma, por privacidade.", 445, 42)}
{ab(GRUPOS, 60, 620, 1.5)}
{tag("agrupadas por assunto", "w", 640, 420, -4, 34)}{tag("chegam aos poucos", "k", 700, 500, 3, 32)}
{blk("você lê o assunto,", 1040, 60, -1.5)}{blk("não a <em>palavra exata</em>", 1118, 76, 1)}
{pill("e ainda tem uma régua →", 1204, 66, -2, 36)}{dots(3, TS)}{nxt()}"""
w("csc_03", P(b))

FAIXA = '''<div class="pn" style="width:900px"><div class="hd"><span>Parcela de impressões em IA · grupo "garrafa térmica trilha"</span></div>
<div class="bk"><div>0–20%</div><div>20–40%</div><div class="on">40–60%</div><div>60–80%</div><div>80–100%</div></div></div>'''
b = f"""{chip(NS)}{logo()}
{big("5 faixas", 150, 170, OR)}{big("de 20 pontos", 300, 116)}
{sub("Só para grupos com mais de 100 impressões.", 440, 40)}
{ab(FAIXA, 60, 560, -1.5)}
{tag("&gt; 100 impressões", "w", 62, 830, -3, 38)}{tag("exemplo ilustrativo", "k", 480, 850, 3, 32)}
{blk("dá a escala, não", 1040, 60, -1.5)}{blk("o <em>número exato</em>", 1118, 76, 1)}
{pill("agora, o que eu faria →", 1204, 66, -2, 36)}{dots(4, TS)}{nxt()}"""
w("csc_04", P(b))

def ctrc(nome, v, cor, sub_):
    return f'''<div class="pn" style="width:400px;text-align:left"><div class="hd"><span>{nome}</span></div><div style="font-family:'ID';font-weight:700;font-size:110px;letter-spacing:-.05em;line-height:.9;color:{cor}">{v}</div><div style="font-family:'MO';font-size:17px;color:#6B6E73;margin-top:10px">{sub_}</div></div>'''
b = f"""{org(470)}{chip(NS)}{logo()}
{tag("passo 1", "o", 62, 150, -3, 40)}
{big("Compare<br>o CTR", 240, 150)}{sub("da IA com o da busca comum, por grupo.", 520, 40, "right:200px")}
{ab(ctrc("recursos de IA", "4,0%", OR, "grupo: garrafa trilha"), 70, 610, -3)}
{ab(ctrc("busca comum", "6,8%", INK, "mesmo grupo"), 560, 640, 3)}
{blk("onde a IA tira clique,", 1040, 60, -1.5)}{blk("a <em>diferença</em> aparece", 1118, 76, 1)}
{pill("números ilustrativos →", 1204, 66, -2, 36)}{dots(5, TS)}{nxt()}"""
w("csc_05", P(b))

VENDE = '''<div class="pn" style="width:920px"><div class="hd"><span>Grupos × vendas · ilustrativo</span><span>GA4 ou CRM</span></div>
<table class="tb"><tr><th>grupo</th><th>CTR IA</th><th>vende?</th></tr>
<tr><td>garrafa térmica preço</td><td>3,1%</td><td><span class="mt a">vende</span></td></tr>
<tr><td>garrafa térmica trilha</td><td>4,0%</td><td><span class="mt a">vende</span></td></tr>
<tr><td>como limpar garrafa</td><td>1,2%</td><td><span class="mt g">só visita</span></td></tr></table></div>'''
b = f"""{chip(NS)}{logo()}
{tag("passo 2", "o", 62, 150, -3, 40)}
{big("Separe<br>o que vende", 240, 140)}{sub("Clique de quem lê não paga a conta.", 500, 40)}
{ab(VENDE, 60, 600, 1.5)}
{tag("cruze com GA4 ou CRM", "k", 560, 900, -3, 34)}
{blk("perder clique de dúvida", 1040, 60, -1.5, 52)}{blk("pesa menos que de <em>compra</em>", 1118, 76, 1, 52)}
{pill("e então olhe a busca paga →", 1204, 66, -2, 36)}{dots(6, TS)}{nxt()}"""
w("csc_06", P(b))

PAGA = """<div class="sc"><div class="sbar"><i></i>garrafa térmica preço</div>
<div class="res"><span><span class="ad">Patrocinado</span>lojaexemplo.com.br</span><b>Garrafa térmica 750 ml · R$ 129</b><p>Parede dupla, frete em 2 dias úteis...</p></div>
<div class="aio"><div class="t">Resposta de IA</div><p>Modelos de 750 ml custam em média...</p><div class="ln"><i></i><div><b>Aura Garrafas</b><br>Tabela de preços</div></div></div>
<div class="res"><span>lojaexemplo.com.br</span><b>Garrafas térmicas · Loja Exemplo</b><p>Escolha por tamanho e cor...</p></div></div>"""
CK7 = '''<div class="pn ck" style="width:560px;padding:14px 26px"><div class="hd" style="margin:8px 0 0"><span>Passos 3 e 4</span></div>
<div><span class="y">3</span>Ver onde o anúncio já cobre</div><div><span class="y">4</span>Reservar verba só onde o clique caiu e vende</div></div>'''
b = f"""{org(470)}{chip(NS)}{logo()}
{big("Só então,<br>verba", 150, 160)}{sub("de busca paga para cobrir o orgânico.", 445, 40, "right:330px")}
{ab(CK7, 50, 590, -2)}
{phone_(PAGA, 712, 520, 5, 1.1)}
{tag("ilustrativo", "k", 760, 450, 4, 30)}
{blk("verba nova só onde", 1040, 60, -1.5)}{blk("o clique <em>caiu e vende</em>", 1118, 76, 1)}
{pill("o resto é leitura de tendência →", 1204, 66, -2, 36)}{dots(7, TS)}{nxt()}"""
w("csc_07", P(b))

b = f"""{chip(NS)}{logo()}{av(60, 150, 200, -5)}
{blk("você já abriu", 400, 60, -1.5, 66)}{blk("esse relatório no", 490, 76, 1, 66)}{blk("seu <em>Search Console</em>?", 580, 60, -1, 66)}
{card('<div class="n">A</div><div><b>já abri e comparei</b></div>', 60, 730, -3, 440)}
{card('<div class="n">B</div><div><b>ainda não abri</b></div>', 540, 760, 3, 420)}
{pill("me conta nos comentários →", 940, 66, -2, 44)}
{ft(FS, 90)}{dots(8, TS)}"""
w("csc_08", P(b, "", "fr o"))

# =================== 08/12 · Estático Black Friday Google (notícia) ===================
CHAT = """<div class="sc"><div class="sch" style="padding:8px 12px;font-weight:600;font-size:13px;border-bottom:1px solid #ECEEF1">Assistente de IA</div><div class="chat">
<div class="u">isso é uma boa oferta? air fryer 5 l por R$ 349</div>
<div class="a"><b>Loja Exemplo</b>Preço 12% abaixo da média de 30 dias.<div class="r"><span>devolução</span><em>30 dias</em></div><div class="r"><span>retirada</span><em>hoje</em></div><div class="r"><span>avaliações</span><em>4,6 · 812</em></div></div>
<div class="u">e a Loja B?</div>
<div class="a"><b>Loja B</b>Preço parecido.<div class="r"><span>devolução</span><span style="color:#B42318;font-weight:600">não informada</span></div></div></div></div>"""
b = f"""{org(450)}{chip("Black Friday · dados do Google")}{logo()}
{big("+5.000%", 150, 200, OR)}{big("buscas por<br>devolução", 330, 118)}{av(850, 300, 170, 6)}
{sub("“política de devolução para pedidos online”", 560, 32)}
{phone_(CHAT, 700, 590, 5, 1.12)}
{tag("“é uma boa oferta?” +190%", "w", 62, 650, -3, 36)}{tag("“vale a pena” +165%", "k", 100, 734, 2, 36)}
{card('<div class="n">+110%</div><div><b>retirada no mesmo dia</b><small>na busca</small></div>', 60, 836, -3, 470)}
{blk("o comprador pergunta", 1040, 60, -1.5)}{blk("para a IA <em>antes</em> do clique", 1118, 76, 1, 52)}
{pill("deixe a resposta na página →", 1204, 66, -2, 36)}
{ft("Fonte: Google, The Keyword, 30.11.26 · país não informado · tela ilustrativa")}"""
w("p_devolucao", P(b))

# =================== 09/12 · Vídeo: criativo é a nova segmentação (método) ===================
AD = """<div class="sc"><div class="adv"><div class="hdr"><i></i><div>Aura Garrafas<span>Patrocinado</span></div></div>
<div class="img"><div class="bt"></div></div><div class="cap">Gelada por 12 horas na trilha inteira.</div>
<div class="cta"><span>auragarrafas.com.br</span><u>Comprar</u></div></div>
<div class="adv"><div class="hdr"><i></i><div>Aura Garrafas<span>Patrocinado</span></div></div><div class="cap"><b>2 garrafas por R$ 189</b> · frete grátis acima de R$ 199 (ilustrativo)</div>
<div class="cta"><span>auragarrafas.com.br</span><u>Comprar</u></div></div></div>"""
b = f"""{org(470)}{chip("Método · teste de criativo")}{logo()}
{big("A peça", 150, 170)}{big("escolhe", 335, 170)}{big("o público", 490, 112, OR)}{av(860, 200, 160, 6)}
{sub("com público aberto no Meta Ads.", 612, 36)}
{phone_(AD, 712, 600, 6, 1.06)}
{tag("dor", "k", 62, 680, -4, 40)}{tag("prova", "w", 220, 700, 3, 40)}{tag("oferta", "o", 70, 785, 2, 40)}{tag("objeção", "w", 280, 800, -3, 40)}
{card('<div><b>mesmo público aberto</b><small>mesma meta · muda o ângulo</small></div>', 60, 900, -2, 470)}
{blk("teste o ângulo,", 1040, 60, -1.5)}{blk("não só o <em>formato</em>", 1118, 76, 1)}
{pill("4 ângulos · 2 semanas · custo por venda →", 1204, 66, -2, 34)}
{ft("Anúncio e marca ilustrativos")}"""
w("p_criativo", P(b))

# =================== 10/12 · Ignite: janeiro se decide em dezembro ===================
dias = "".join(f'<span>{d}</span>' for d in "STQQSSD")
cel = '<div class="e"></div>' + "".join(f'<div class="{"p" if 1 <= d <= 15 else ("x" if d in (24, 25, 31) else "")}">{d}</div>' for d in range(1, 32))
CAL = f'<div class="pn" style="width:560px"><div class="hd"><span>Dezembro 2026</span><span>planejar</span></div><div class="cal">{dias}{cel}</div></div>'
CK4 = '''<div class="pn ck" style="width:470px;padding:14px 24px"><div class="hd" style="margin:8px 0 0"><span>4 perguntas · dados do 4º tri</span></div>
<div><span class="y">1</span>O que escalar</div><div><span class="y">2</span>O que cortar</div><div><span class="y">3</span>O que testar</div><div><span class="y">4</span>Quanto reservar</div></div>'''
b = f"""{org(470)}{chip("Ignit Agency · RAIO-X")}{logo()}
{big("Janeiro<br>se decide", 150, 160)}{big("em dezembro", 430, 104, OR)}{av(850, 190, 170, 6)}
{ab(CAL, 50, 570, -2.5, .98)}
{ab(CK4, 590, 600, 3)}
{tag("verba de janeiro: ?", "k", 62, 1000, -3, 36)}
{blk("planeje com os dados", 1056, 60, -1.5, 52)}{blk("do <em>último trimestre</em>", 1126, 76, 1, 52)}
{pill("comente RAIO-X que eu te chamo →", 1204, 66, -2, 34)}
{ft("Calendário ilustrativo", 28)}"""
w("p_janeiro", P(b))

# =================== 11/12 · Carrossel Angiclin (experiência própria) ===================
NA = "Google Ads · clínica"; TA = 7
AGENDA = """<div class="sc"><div class="sch" style="padding:8px 12px;font-weight:600;font-size:13px;border-bottom:1px solid #ECEEF1">Agenda · consultas</div><div class="ag">
<div class="d">quinta-feira</div>
<div class="sl on"><b>08:30</b>Consulta marcada<em>Google Ads</em></div>
<div class="sl"><b>09:15</b>Retorno</div>
<div class="sl on"><b>10:00</b>Consulta marcada<em>Google Ads</em></div>
<div class="sl on"><b>11:30</b>Consulta marcada<em>Google Ads</em></div>
<div class="sl"><b>14:00</b>Retorno</div>
<div class="sl on"><b>15:30</b>Consulta marcada<em>Google Ads</em></div>
<div class="sl"><b>16:15</b>Horário livre</div></div></div>"""
LOCAL = """<div class="sc"><div class="sbar"><i></i>consulta clínica perto de mim</div>
<div class="res"><span><span class="ad">Patrocinado</span>clinicaexemplo.com.br</span><b>Consulta com especialista · agende hoje</b><p>Atendimento particular e convênios. Horários nesta semana.</p></div>
<div class="res"><span>Mapa</span><b>Clínica Exemplo · 1,8 km</b><p>Aberto até 19h · Ligar · Rotas</p></div>
<div class="res"><span>guiadesaude.com.br</span><b>Quando procurar um especialista</b><p>Sinais que pedem avaliação...</p></div></div>"""
FA = "Resultado real da conta Angiclin · só Google Ads · telas ilustrativas"

b = f"""{org(470)}{chip(NA)}{logo()}
{big("+49%", 150, 220, OR)}{big("em marcações", 350, 104)}{av(840, 170, 180, 6)}
{sub("com R$ 1 mil por mês, só Google Ads.", 470, 38)}
{phone_(AGENDA, 712, 540, 6, 1.1)}
{tag("+63% em contatos", "w", 62, 600, -3, 40)}{tag("1 canal", "k", 120, 690, 2, 40)}
{card('<div class="n">R$ 1 mil</div><div><b>por mês</b><small>verba total</small></div>', 60, 800, -3, 460)}
{blk("verba pequena pede", 1040, 60, -1.5)}{blk("a <em>métrica certa</em>", 1118, 76, 1)}
{pill("arrasta para ver os números →", 1204, 66, -2, 36)}{dots(1, TA)}"""
w("cang_01", P(b))

b = f"""{chip(NA)}{logo()}
{big("Os números", 150, 150)}{sub("Na Angiclin, só com Google Ads.", 300, 42)}
{card('<div class="n">+49%</div><div><b>marcações de consulta</b></div>', 60, 470, -3, 560)}
{card('<div class="n">+63%</div><div><b>contatos para consulta</b></div>', 100, 630, 2.5, 560)}
{card('<div class="n">R$ 1 mil</div><div><b>por mês de verba</b></div>', 60, 790, -2, 560)}
{phone_(LOCAL, 712, 420, -5, 1.08)}
{blk("uma conta,", 1040, 60, -1.5)}{blk("<em>um</em> canal", 1118, 76, 1)}
{pill("e uma métrica que paga a conta →", 1204, 66, -2, 36)}{dots(2, TA)}{nxt()}"""
w("cang_02", P(b))

FLUXO = '''<div class="fl"><div class="bx">Clique<small>lê a campanha</small></div><div class="ar">→</div>
<div class="bx">Contato<small>sinal de interesse</small></div><div class="ar">→</div><div class="bx on">Marcação<small>paga a conta</small></div></div>'''
b = f"""{org(470)}{chip(NA)}{logo()}
{big("Quem paga<br>a conta", 150, 150)}{sub("é a consulta marcada.", 430, 44)}
{ab(FLUXO, 40, 560, -1.5, 1.02)}
{tag("clique ajuda a ler", "w", 62, 800, -3, 38)}{tag("não decide nada", "k", 140, 890, 2, 38)}
{blk("em clínica, a meta", 1040, 60, -1.5)}{blk("é a <em>marcação</em>", 1118, 76, 1)}
{pill("o que eu defendo nesse tamanho de conta →", 1204, 66, -2, 34)}{dots(3, TA)}{nxt()}"""
w("cang_03", P(b))

CONVS = '''<div class="pn" style="width:640px;padding:16px 28px"><div class="hd"><span>Conversões · ilustrativo</span><span>principal</span></div>
<div class="tg"><div>Visita ao site<small>secundária</small></div><div class="sw"></div></div>
<div class="tg"><div>Clique no telefone<small>secundária</small></div><div class="sw"></div></div>
<div class="tg"><div>Consulta marcada<small>principal</small></div><div class="sw on"></div></div></div>'''
b = f"""{chip(NA)}{logo()}
{tag("1", "o", 62, 150, -3, 44)}
{big("A meta:<br>marcação", 250, 150)}{sub("e não a visita ao site.", 530, 42)}
{ab(CONVS, 60, 630, -2, 1.3)}
{tag("o resto vira leitura", "k", 600, 600, 3, 34)}
{blk("a plataforma busca", 1080, 60, -1.5, 52)}{blk("o que você <em>pede</em>", 1150, 76, 1, 52)}
{dots(4, TA)}{nxt()}"""
w("cang_04", P(b))

b = f"""{org(470)}{chip(NA)}{logo()}
{tag("2", "o", 62, 150, -3, 44)}
{big("Quem já<br>procura", 240, 150)}{sub("Verba em quem busca a consulta.", 520, 40)}
{phone_(LOCAL, 712, 560, 6, 1.1)}
{tag("intenção alta", "w", 62, 640, -3, 40)}{tag("“perto de mim”", "k", 110, 730, 2, 40)}
{card('<div><b>pesquisa informativa</b><small>vira negativa ou sai</small></div>', 60, 840, -2, 460)}
{blk("verba curta vai", 1040, 60, -1.5)}{blk("para <em>quem já decidiu</em>", 1118, 76, 1)}
{dots(5, TA)}{nxt()}"""
w("cang_05", P(b))

CORTE = '''<div class="pn ck" style="width:470px;padding:14px 24px"><div class="hd" style="margin:8px 0 0"><span>Toda semana</span></div>
<div><span class="y">✓</span>Termos que gastam</div><div><span class="y">✓</span>Horários sem marcação</div><div><span></span>Cortar o que não marca</div></div>'''
b = f"""{chip(NA)}{logo()}
{tag("3 e 4", "o", 62, 150, -3, 44)}
{big("Raio real<br>e corte", 240, 150)}{sub("Região de onde o paciente vem, revista toda semana.", 520, 38, "right:120px")}
{ab('<div class="map"><div class="rd" style="left:0;right:0;top:200px;height:16px"></div><div class="rd" style="top:0;bottom:0;left:300px;width:14px"></div><div class="rd" style="left:0;right:0;top:340px;height:10px"></div><div class="ci"></div><div class="pin"></div><div class="lb">raio ilustrativo</div></div>', 60, 620, -2.5, .95)}
{ab(CORTE, 580, 640, 3)}
{blk("verba pequena não", 1080, 60, -1.5, 52)}{blk("sobra para <em>busca errada</em>", 1150, 76, 1, 52)}
{dots(6, TA)}{nxt()}"""
w("cang_06", P(b))

b = f"""{chip(NA)}{logo()}{av(60, 150, 200, -5)}
{blk("qual é a conversão", 400, 60, -1.5, 66)}{blk("principal da sua", 490, 76, 1, 66)}{blk("<em>conta</em> hoje?", 580, 60, -1, 66)}
{card('<div class="n">A</div><div><b>visita ao site</b></div>', 60, 730, -3, 330)}
{card('<div class="n">B</div><div><b>contato</b></div>', 380, 790, 3, 300)}
{card('<div class="n">C</div><div><b>marcação</b></div>', 690, 730, -2, 320)}
{pill("me conta nos comentários →", 960, 66, -2, 44)}
{ft(FA, 90)}{dots(7, TA)}"""
w("cang_07", P(b, "", "fr o"))

# =================== Capa do artigo (1920x1080) ===================
QUADRO = '''<div class="pn" style="width:700px"><div class="hd"><span>Quadro de testes · exemplo ilustrativo</span><span>dezembro</span></div>
<table class="tb" style="font-size:24px"><tr><th>hipótese</th><th>prazo</th><th>corte</th><th>decisão</th></tr>
<tr><td>ângulo dor × oferta</td><td>2 sem.</td><td>30 vendas</td><td><span class="mt a">escalar</span></td></tr>
<tr><td>preço acima da dobra</td><td>3 sem.</td><td>+15% conv.</td><td><span class="mt">ajustar</span></td></tr>
<tr><td>público semelhante</td><td>2 sem.</td><td>R$ 2 mil</td><td><span class="mt g">encerrar</span></td></tr>
<tr><td>vídeo de 6 s</td><td>2 sem.</td><td>30 vendas</td><td><span class="mt g">em teste</span></td></tr></table></div>'''
b = f"""<div class="org" style="left:1180px;top:0;height:auto"></div>{chip("Artigo · growth")}
<div class="logo" style="right:60px"><span>{RAIO.format(c=OR)}</span>IGNIT AGENCY</div>
{big("Growth é<br>rotina de teste", 190, 120)}{tag("hipótese · prazo · corte · registro", "o", 62, 470, -3, 48)}
{sub("O critério de corte vem antes do resultado. O registro vale mais que o teste.", 620, 38, "width:980px")}{av(920, 790, 190, 6)}
{blk("a resposta <em>fica</em> na conta", 840, 60, -1.5, 52)}
{ab(QUADRO, 1150, 330, 2.5, 1.04)}"""
w("art_capa", P(b, "", "fr wide"))
print("ok")
