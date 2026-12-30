"""Peças da semana 28/12/2026 a 01/01/2027 · LinkedIn pessoal do Cristiano (linguagem 'criador').
Uso: python3 semana.py  (gera html/ ao lado; render feito por build.sh)"""
from base_semana import *

X2 = """
/* fatura */
.fat{font-family:"IT"}
.fat .ln{display:flex;justify-content:space-between;align-items:center;padding:13px 0;border-bottom:1.5px solid #ECEAE5;font-size:27px}
.fat .ln:last-child{border:0}
.fat .ln b{font-family:"ID";font-weight:700;font-size:30px;letter-spacing:-.02em}
.fat .ln.hl{background:#FFF1EA;margin:0 -14px;padding:13px 14px;border-radius:12px;border:0}
.fat .ln.hl b{color:#D9480F}
.fat .ln.tt b{font-size:40px}
.fat small{font-family:"MO";font-size:15px;color:#6B6E73;letter-spacing:.04em}
/* barras */
.bars{display:flex;align-items:flex-end;gap:40px;height:300px;padding:0 20px}
.bars div{width:170px;border-radius:16px 16px 6px 6px;background:#141518;position:relative}
.bars div.o{background:#D9480F}
.bars div b{position:absolute;top:-70px;left:0;right:0;text-align:center;font-family:"ID";font-weight:700;font-size:56px;letter-spacing:-.04em;color:#141518}
.bars div span{position:absolute;bottom:-46px;left:-20px;right:-20px;text-align:center;font-family:"MO";font-size:18px;color:#55585D;letter-spacing:.04em;text-transform:uppercase}
/* nomes de campanha */
.nm{font-family:"MO";font-size:22px}
.nm div{display:flex;align-items:center;gap:12px;padding:11px 0;border-bottom:1.5px solid #ECEAE5}
.nm div:last-child{border:0}
.nm i{width:14px;height:14px;border-radius:50%;background:#23764A;flex:none}
.nm i.off{background:#C9C6BE}
.nm s{text-decoration-thickness:3px;text-decoration-color:#D9480F;color:#6B6E73}
.nm em{font-style:normal;background:#141518;color:#fff;border-radius:6px;padding:2px 7px;margin-right:2px}
.nm em.a{background:#D9480F}
/* dashboard */
.db .kp b{font-size:36px;white-space:nowrap}
.db .row{display:flex;gap:14px;margin-top:14px}
.db .bx{flex:1;background:#F6F5F2;border-radius:16px;padding:14px 16px}
.db .bx small{display:block;font-family:"MO";font-size:15px;letter-spacing:.06em;text-transform:uppercase;color:#6B6E73;margin-bottom:8px}
.db .ch{display:flex;justify-content:space-between;font-family:"IT";font-size:22px;padding:5px 0}
.db .ch em{font-style:normal;font-weight:600}.db .ch em.up{color:#23764A}.db .ch em.dn{color:#B42318}
.db .nt{font-family:"IT";font-size:20px;padding:6px 0;border-bottom:1px solid #E7E4DD}.db .nt:last-child{border:0}
.db .nt b{font-family:"MO";font-weight:500;font-size:16px;color:#D9480F;margin-right:8px}
/* whatsapp */
.wa{height:calc(100% - 40px);background:#EFEAE2;display:flex;flex-direction:column}
.wa .hd2{background:#1F2C33;color:#fff;padding:9px 12px;font-size:12px;font-weight:600;display:flex;gap:8px;align-items:center}
.wa .hd2 i{width:22px;height:22px;border-radius:50%;background:#D9480F}
.wa .m{margin:5px 10px;padding:7px 9px;border-radius:10px;font-size:10.8px;max-width:84%;line-height:1.35;box-shadow:0 1px 0 rgba(0,0,0,.08)}
.wa .m.r{background:#fff;align-self:flex-start}
.wa .m.s{background:#D9FDD3;align-self:flex-end}
.wa .m small{display:block;text-align:right;font-size:8.5px;color:#6B7280;margin-top:2px}
.wa .tag2{align-self:center;background:#FFF1EA;color:#C2410C;font-size:9.5px;font-weight:700;border-radius:8px;padding:3px 8px;margin:6px 0;letter-spacing:.03em;text-transform:uppercase}
/* anúncio de loja */
.ls{height:calc(100% - 40px);background:#fff;font-size:11px}
.ls .img{height:170px;background:#E9E5DD;position:relative}
.ls .box{position:absolute;left:50%;bottom:24px;transform:translateX(-50%);width:120px;height:96px;background:#D9480F;border-radius:10px}
.ls .box:before{content:"";position:absolute;left:52px;top:0;bottom:0;width:16px;background:#fff}
.ls .box:after{content:"";position:absolute;left:0;right:0;top:36px;height:14px;background:#fff}
.ls .tx{padding:8px 10px}.ls .tx b{display:block;font-size:13px}
.ls .pr{display:flex;gap:6px;flex-wrap:wrap;padding:0 10px 6px}
.ls .pr span{background:#F1F2F4;border-radius:6px;padding:3px 6px;font-size:10px;font-weight:600}
.ls .pr span.o{background:#FFF1EA;color:#C2410C}
.ls .stk{margin:4px 10px;border:1.5px solid #E2E4E8;border-radius:10px;padding:7px 9px;font-size:10.5px}
.ls .stk em{font-style:normal;color:#23764A;font-weight:700}
.ls .bt2{margin:8px 10px;background:#141518;color:#fff;border-radius:9px;text-align:center;padding:8px;font-weight:600;font-size:11.5px}
/* chat IA largo */
.ia{font-family:"IT";font-size:24px}
.ia .u{background:#141518;color:#fff;border-radius:20px 20px 6px 20px;padding:12px 18px;margin-left:auto;width:fit-content;max-width:80%}
.ia .a{background:#F6F5F2;border-radius:20px 20px 20px 6px;padding:14px 18px;margin-top:12px;max-width:94%}
.ia .a b{display:block;font-family:"MO";font-weight:500;font-size:15px;color:#6B6E73;letter-spacing:.06em;text-transform:uppercase;margin-bottom:6px}
.ia .pd{display:flex;align-items:center;gap:12px;background:#fff;border-radius:14px;padding:10px 12px;margin-top:8px;font-size:21px}
.ia .pd i{width:44px;height:44px;border-radius:10px;background:#141518;flex:none}
.ia .pd.o i{background:#D9480F}
.ia .pd em{font-style:normal;margin-left:auto;font-family:"MO";font-size:15px;color:#23764A}
"""
def P2(body, cls="fr"): return P(body, X2, cls)

X3 = """
.hb{font-family:"IT"}
.hb .r{display:grid;grid-template-columns:190px 1fr 110px;align-items:center;gap:14px;padding:9px 0}
.hb .r span{font-family:"ID";font-weight:600;font-size:28px;letter-spacing:-.02em}
.hb .r i{display:block;height:34px;border-radius:8px;background:#C9C6BE}
.hb .r i.o{background:#D9480F}.hb .r i.k{background:#141518}
.hb .r b{font-family:"ID";font-weight:700;font-size:30px;text-align:right}
.gm{font-family:"IT";font-size:19px}
.gm .t{display:flex;gap:8px;margin-bottom:12px}.gm .t span{background:#F1F2F4;border-radius:8px;padding:5px 10px;font-size:16px;font-weight:600}
.gm .t span.on{background:#141518;color:#fff}
.gm .rw{display:grid;grid-template-columns:1fr 110px 110px;padding:9px 0;border-bottom:1.5px solid #F1EFEA}
.gm .rw:last-child{border:0}.gm .rw.h{font-family:"MO";font-size:14px;color:#6B6E73;text-transform:uppercase;letter-spacing:.06em}
"""
def P3(body, cls="fr"): return P(body, X2 + X3, cls)
def hb(rows, w_=900):
    mx = max(v for _, v, _ in rows)
    r = "".join(f'<div class="r"><span>{n}</span><i class="{c}" style="width:{v/mx*100:.0f}%"></i><b>{str(v).replace(".", ",")}%</b></div>' for n, v, c in rows)
    return f'<div class="pn hb" style="width:{w_}px"><div class="hd"><span>Compra de mídia por agências · jan a set 2026</span><span>% do total</span></div>{r}</div>'


X4 = """
.aio2{margin:4px 10px;border-radius:14px;background:#FFF6F1;border:1.5px solid #F2C8B4;padding:9px 10px}
.aio2 .t{font-size:9.5px;font-weight:600;color:#C2410C;letter-spacing:.03em;text-transform:uppercase;margin-bottom:5px}
.aio2 p{font-size:10.5px;color:#374151;margin-bottom:6px}
.spn{background:#fff;border:1.5px solid #E7E4DD;border-radius:10px;padding:6px 7px;margin-top:5px;font-size:9.5px;display:flex;gap:7px;align-items:center}
.spn i{width:34px;height:34px;border-radius:7px;background:#141518;flex:none}
.spn i.o{background:#D9480F}
.spn b{display:block;font-size:10.5px}.spn em{font-style:normal;font-weight:700}
.spn u{text-decoration:none;font-size:8px;font-weight:700;color:#141518;background:#F1F2F4;border-radius:4px;padding:1px 4px;margin-left:auto;align-self:flex-start}
.gen{background:#FFF1EA;border-left:3px solid #D9480F;padding:3px 6px;border-radius:4px;font-size:9.5px;color:#7C2D12;margin-top:4px}
/* anúncio grande */
.adw{background:#fff;border-radius:22px;padding:20px 22px;box-shadow:0 2px 0 rgba(20,21,24,.08),0 26px 30px -16px rgba(20,21,24,.5);font-family:"IT"}
.adw .lb{font-family:"MO";font-size:15px;letter-spacing:.08em;text-transform:uppercase;color:#6B6E73;margin-bottom:10px}
.adw .pr{display:flex;gap:16px;align-items:center}
.adw .pr i{width:110px;height:110px;border-radius:16px;background:#141518;flex:none;position:relative}
.adw .pr i:after{content:"";position:absolute;left:38px;top:18px;width:34px;height:74px;border-radius:10px 10px 6px 6px;background:#D9480F}
.adw .pr b{display:block;font-family:"ID";font-weight:700;font-size:32px;letter-spacing:-.02em}
.adw .pr span{font-size:22px;color:#4B5563}
.adw .gt{margin-top:14px;background:#FFF1EA;border-left:6px solid #D9480F;border-radius:10px;padding:12px 14px;font-size:22px;color:#7C2D12}
.adw .gt small{display:block;font-family:"MO";font-size:14px;letter-spacing:.06em;text-transform:uppercase;color:#C2410C;margin-bottom:4px}
/* marketplace */
.mk{height:calc(100% - 40px);background:#fff;font-size:11px}
.mk .top{background:#FFE14D;padding:8px 10px;display:flex;gap:6px;align-items:center}
.mk .top span{flex:1;background:#fff;border-radius:6px;padding:5px 8px;color:#6B7280;font-size:10px}
.mk .ban{margin:8px;border-radius:12px;background:#141518;color:#fff;padding:12px;position:relative;height:120px}
.mk .ban b{display:block;font-size:15px;line-height:1.1;width:60%}
.mk .ban em{font-style:normal;position:absolute;right:10px;top:10px;background:#D9480F;border-radius:999px;width:56px;height:56px;display:grid;place-items:center;font-weight:800;font-size:13px;text-align:center;line-height:1}
.mk .ban small{position:absolute;left:12px;bottom:8px;font-size:8.5px;color:#C9C6BE}
.mk .gr{display:grid;grid-template-columns:1fr 1fr;gap:6px;padding:0 8px}
.mk .gr div{border:1px solid #ECEEF1;border-radius:8px;padding:6px}
.mk .gr i{display:block;height:62px;border-radius:6px;background:#E9E5DD;margin-bottom:4px}
.mk .gr b{font-size:10.5px}.mk .gr span{display:block;font-size:9px;color:#23764A;font-weight:600}
.mk .gr u{text-decoration:none;font-size:7.5px;color:#6B7280}
/* linha do tempo */
.tl{position:relative;padding-left:46px}
.tl:before{content:"";position:absolute;left:16px;top:10px;bottom:10px;width:5px;border-radius:3px;background:#E7E4DD}
.tl div{position:relative;padding:12px 0;font-family:"ID";font-weight:600;font-size:30px;letter-spacing:-.02em}
.tl div:before{content:"";position:absolute;left:-38px;top:20px;width:22px;height:22px;border-radius:50%;background:#141518;border:4px solid #fff}
.tl div.o:before{background:#D9480F}.tl div.q:before{background:#C9C6BE}
.tl small{display:block;font-family:"MO";font-weight:400;font-size:16px;letter-spacing:.06em;color:#6B6E73;text-transform:uppercase}
/* página */
.lp{height:calc(100% - 40px);background:#fff;font-size:11px;position:relative}
.lp .hero{height:150px;background:#E9E5DD;margin:8px;border-radius:12px;position:relative}
.lp .ld{position:absolute;inset:0;display:grid;place-items:center;font-size:10px;color:#6B7280}
.lp .ld:before{content:"";width:28px;height:28px;border-radius:50%;border:4px solid #C9C6BE;border-top-color:#D9480F;margin-bottom:30px}
.lp .tx{padding:4px 12px}.lp .tx b{display:block;font-size:13px}.lp .tx p{color:#6B7280;font-size:10px}
.lp .fm{margin:6px 12px;display:flex;flex-direction:column;gap:5px}
.lp .fm i{display:block;height:20px;border:1px solid #D6D3CC;border-radius:6px;font-style:normal;font-size:8.5px;color:#9CA3AF;padding:3px 6px}
.lp .bt{margin:6px 12px;background:#C9C6BE;color:#fff;border-radius:8px;text-align:center;padding:7px;font-weight:600}
"""
def P4(body, cls="fr"): return P(body, X2 + X3 + X4, cls)

