"""Gera as páginas HTML do guia 'Claude no Marketing' (1080x1920) e as capas de captação."""
import sys, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "sistema"))
from criador import CSS, RAIO, OR, INK, PAPER, logo, chip, tag, blk, pill, phone
from conteudo import CAPS

OUT = HERE / "html"; OUT.mkdir(exist_ok=True)
TOTAL = 15
AV = (HERE.parent / "avatar" / "avatar.png").as_uri()

EXTRA = f"""
.fr.v{{height:1920px}}
.band{{position:absolute;left:0;right:0;top:0;background:{OR}}}
.band:before{{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(0,0,0,.10) 1.3px,transparent 1.6px);background-size:30px 30px}}
.capt{{position:absolute;left:60px;right:250px;top:168px;font-weight:700;font-size:108px;line-height:.88;letter-spacing:-.045em;text-transform:uppercase;color:{INK}}}
.capsub{{position:absolute;left:64px;right:300px;font-weight:500;font-size:38px;line-height:1.15;letter-spacing:-.02em;color:{INK}}}
.circ{{position:absolute;width:190px;height:190px;border-radius:50%;background:{INK};color:#FF7A3D;display:grid;place-items:center;font-weight:700;font-size:112px;letter-spacing:-.05em;box-shadow:0 22px 26px -14px rgba(20,21,24,.5)}}
.cards{{position:absolute;left:56px;right:56px;bottom:112px;display:flex;flex-direction:column;justify-content:space-between}}
.pc{{background:#fff;border-radius:24px;padding:26px 30px 28px;box-shadow:0 2px 0 rgba(20,21,24,.08),0 22px 26px -16px rgba(20,21,24,.42)}}
.pc h3{{display:flex;align-items:center;gap:16px;font-weight:700;font-size:37px;letter-spacing:-.025em;line-height:1.05;margin-bottom:14px}}
.pc h3 span{{flex:none;font-family:"MO";font-weight:500;font-size:24px;letter-spacing:.02em;background:{OR};color:#fff;padding:6px 12px 6px 14px;border-radius:8px}}
.pc p{{font-family:"IT";font-size:30px;line-height:1.36;color:#2A2C31;letter-spacing:-.005em}}
.pc p b{{font-weight:600;color:#B83A08}}
.rod{{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;font-family:"MO";font-size:22px;letter-spacing:.06em;text-transform:uppercase;color:rgba(20,21,24,.7)}}
.o .rod{{color:rgba(20,21,24,.8)}}
/* chat (capa) */
.chat{{position:absolute;background:#fff;border-radius:28px;overflow:hidden;box-shadow:0 2px 0 rgba(20,21,24,.08),0 40px 50px -24px rgba(20,21,24,.55)}}
.chat .hd{{display:flex;align-items:center;gap:12px;padding:20px 26px;border-bottom:1.5px solid #ECE9E3;font-family:"IT";font-weight:600;font-size:28px}}
.chat .hd i{{width:14px;height:14px;border-radius:50%;background:#D7D3CB}}
.chat .bd{{padding:26px;display:flex;flex-direction:column;gap:20px}}
.me{{align-self:flex-end;max-width:86%;background:{INK};color:#fff;font-family:"IT";font-size:28px;line-height:1.32;padding:18px 22px;border-radius:22px 22px 6px 22px}}
.me b{{color:#FF7A3D;font-weight:600}}
.ai{{display:flex;flex-direction:column;gap:12px}}
.ai .ln{{height:16px;border-radius:8px;background:#ECE9E3}}
.ai .tb{{display:grid;grid-template-columns:1.4fr 1fr 1fr;gap:8px;margin-top:6px}}
.ai .tb div{{height:34px;border-radius:8px;background:#F4F2EE;font-family:"MO";font-size:22px;display:flex;align-items:center;padding-left:10px;color:#55585E}}
.ai .tb .h{{background:{INK};color:#fff}}
.ai .tb .r{{background:#FBE3D7;color:#8A2E08}}
/* regras e sumario */
.rg{{position:absolute;left:60px;right:60px;display:flex;flex-direction:column;gap:22px}}
.rc{{background:#fff;border-radius:24px;padding:24px 28px;display:flex;gap:22px;align-items:flex-start;box-shadow:0 2px 0 rgba(20,21,24,.08),0 22px 26px -16px rgba(20,21,24,.42)}}
.rc .n{{flex:none;width:76px;height:76px;border-radius:50%;background:{OR};color:#fff;display:grid;place-items:center;font-weight:700;font-size:44px}}
.rc b{{display:block;font-weight:700;font-size:36px;letter-spacing:-.025em;margin-bottom:6px}}
.rc p{{font-family:"IT";font-size:28px;line-height:1.34;color:#2A2C31}}
.sum{{position:absolute;left:60px;right:60px;background:{INK};color:#fff;border-radius:26px;padding:30px 34px;box-shadow:0 30px 40px -20px rgba(20,21,24,.6)}}
.sum small{{display:block;font-family:"MO";font-size:24px;letter-spacing:.1em;text-transform:uppercase;color:#FF7A3D;margin-bottom:14px}}
.sum .gr{{display:grid;grid-template-columns:1fr 1fr;column-gap:34px}}
.sum .it{{display:flex;gap:14px;align-items:baseline;padding:11px 0;border-bottom:1px solid #33363B;font-family:"IT";font-weight:500;font-size:29px}}
.sum .it span{{font-family:"MO";font-size:24px;color:#FF7A3D}}
/* dm (final) */
.dm{{padding:14px 14px;display:flex;flex-direction:column;gap:10px;font-size:15.5px;line-height:1.3}}
.dm .top{{display:flex;align-items:center;gap:8px;padding:6px 2px 10px;border-bottom:1px solid #E3E3E6;font-weight:600;font-size:13px}}
.dm .top i{{width:26px;height:26px;border-radius:50%;background:{INK};display:grid;place-items:center}}
.dm .top i svg{{height:15px}}
.dm .u{{align-self:flex-end;background:#3A64F0;color:#fff;padding:8px 12px;border-radius:16px 16px 4px 16px;font-weight:600}}
.dm .a{{align-self:flex-start;max-width:85%;background:#fff;border:1px solid #E3E3E6;padding:8px 12px;border-radius:16px 16px 16px 4px}}
.dm .pdf{{align-self:flex-start;display:flex;gap:8px;align-items:center;background:#fff;border:1px solid #E3E3E6;padding:8px 10px;border-radius:12px;font-weight:600}}
.dm .pdf u{{text-decoration:none;background:{OR};color:#fff;font-size:10px;padding:3px 5px;border-radius:4px}}
/* capas */
.thumb{{position:absolute;border-radius:18px;overflow:hidden;box-shadow:0 2px 0 rgba(20,21,24,.1),0 30px 40px -18px rgba(20,21,24,.6)}}
.thumb img{{display:block;width:100%}}
.av{{position:absolute;width:210px;height:210px;border-radius:50%;box-shadow:0 18px 24px -12px rgba(20,21,24,.55)}}
.av img{{width:100%;height:100%;border-radius:50%}}
"""


def doc(body, cls="fr v", title="Claude no Marketing · Ignit Agency"):
    return (f'<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>{title}</title>'
            f'<style>{CSS}{EXTRA}</style></head><body><div class="{cls}"><div class="dots"></div>{body}</div></body></html>')


def rod(n):
    return f'<div class="rod" data-fino><span>Ignit Agency · Claude no Marketing</span><span>{n:02d} / {TOTAL}</span></div>'


def br(t):  # destaca o que vai entre colchetes
    return re.sub(r"\[([^\]]+)\]", r"<b>[\1]</b>", t)


def capa():
    chat = (f'<div class="chat" style="left:110px;top:820px;width:860px;transform:rotate(-2.5deg)">'
            f'<div class="hd"><i></i>Nova conversa<span style="margin-left:auto;font-family:MO;font-size:22px;color:#8E9096">P8.3</span></div>'
            f'<div class="bd"><div class="me">Analise estes dados por criativo: <b>[data, impressões, frequência, CTR e CPA]</b>. Diga quais estão em fadiga e o que colocar no lugar.</div>'
            f'<div class="ai"><div class="ln" style="width:78%"></div><div class="ln" style="width:92%"></div>'
            f'<div class="tb"><div class="h">criativo</div><div class="h">freq.</div><div class="h">status</div>'
            f'<div>vídeo 02</div><div>4,8</div><div class="r">fadiga</div><div>estático 05</div><div>1,9</div><div>ok</div></div>'
            f'<div class="ln" style="width:64%"></div></div></div></div>')
    b = (f'<div class="org" style="top:1330px"></div>'
         f'{chip("Guia gratuito · 12 capítulos")}{logo()}'
         f'<div class="big" style="top:200px;font-size:176px">Claude<br>no<br>marketing</div>'
         f'<div class="sub" style="top:690px;font-size:46px">48 prompts prontos para colar,<br>do briefing ao relatório.</div>'
         f'{chat}'
         f'{tag("Meta · Google · TikTok", "w", 600, 1290, 4, 38)}'
         f'{tag("48 prompts", "k", 70, 1440, -3, 44)}'
         f'{blk("copie, troque o <em>[colchete]</em> e use", 1560, 60, -1.5, 52)}'
         f'{pill("feito por quem roda mídia todo dia →", 1690, 80, -2, 42)}'
         f'<div class="rod" data-fino><span>@ignit.agency</span><span>Exemplo ilustrativo</span></div>')
    return doc(b, "fr v")


def como_usar():
    regras = [("Comece pelo P1.1", "Cole o contexto da sua marca uma vez e peça para o Claude usar em toda a conversa."),
              ("Troque os [colchetes]", "Prompt sem dado real devolve resposta genérica. Cole número, print e texto do cliente."),
              ("Revise antes de publicar", "Preço, número e promessa você confere na fonte. O Claude rascunha, você assina.")]
    rg = "".join(f'<div class="rc"><div class="n">{i}</div><div><b>{t}</b><p>{br(d)}</p></div></div>' for i, (t, d) in enumerate(regras, 1))
    itens = "".join(f'<div class="it"><span>{c[0]}</span>{c[1].capitalize() if c[1] != "UGC" else c[1]}</div>' for c in CAPS)
    b = (f'<div class="band" style="height:470px"></div>{chip("Como usar")}{logo()}'
         f'<div class="big" style="top:170px;font-size:150px">Antes<br>de colar</div>'
         f'<div class="capsub" style="top:470px;color:{INK};left:64px;top:500px">3 regras que mudam a qualidade da resposta.</div>'
         f'<div class="rg" style="top:590px">{rg}</div>'
         f'<div class="sum" style="top:1250px;transform:rotate(-1deg)"><small>Sumário · 12 capítulos</small><div class="gr">{itens}</div></div>'
         f'{rod(2)}')
    return doc(b)


def capitulo(i, c):
    num, sec, tit, sub, ps = c
    cards = ""
    for k, (t, p) in enumerate(ps, 1):
        rot = [-0.6, 0.5, -0.4, 0.6][k - 1]
        cards += f'<div class="pc" style="transform:rotate({rot}deg)"><h3><span>P{int(num)}.{k}</span>{t}</h3><p>{br(p)}</p></div>'
    b = (f'<div class="band" style="height:540px"></div>'
         f'{chip(f"Capítulo {num} · {sec.capitalize()}")}{logo()}'
         f'<div class="capt">{tit}</div>'
         f'<div class="capsub" style="top:420px">{sub}</div>'
         f'<div class="circ" style="right:70px;top:300px;transform:rotate(-6deg)">{num}</div>'
         f'<div class="cards" style="top:590px">{cards}</div>{rod(i)}')
    return doc(b)


def final():
    dm = (f'<div class="dm"><div class="top"><i>{RAIO.format(c=OR)}</i>ignit.agency</div>'
          f'<div class="u">RAIO-X</div>'
          f'<div class="a">Fechado. Me manda o @ da sua conta e o que você investe por mês que eu te digo onde está o vazamento.</div>'
          f'<div class="u">@minhaloja · R$ 3 mil</div>'
          f'<div class="a">Recebido. Te chamo amanhã com os 4 pontos.</div></div>')
    b = (f'{chip("Próximo passo")}{logo()}'
         f'<div class="big" style="top:180px;font-size:132px">Quer isso<br>rodando<br>na sua<br>conta?</div>'
         f'<div class="sub" style="top:690px;font-size:44px;right:80px">A Ignit Agency cuida de mídia paga,<br>criação, dashboard e site.</div>'
         f'{phone(dm, 640, 990, 5, 1.5)}'
         f'{tag("Meta Ads", "w", 70, 900, -3, 42)}'
         f'{tag("Google Ads", "k", 110, 1010, 2, 42)}'
         f'{tag("TikTok Ads", "w", 70, 1120, -2, 42)}'
         f'{blk("manda <em>RAIO-X</em><br>no direct", 1300, 60, -2, 72).replace("white-space:nowrap", "")}'
         f'{pill("@ignit.agency →", 1540, 80, -3, 48)}'
         f'<div class="rod" data-fino><span>Conversa ilustrativa</span><span>{TOTAL:02d} / {TOTAL}</span></div>')
    return doc(b, "fr v o")


def capa_post(kind):
    """kind: ig (Ignite 1080x1350), tt (Ignite 1080x1920), li (LinkedIn Cristiano 1080x1350)."""
    th = lambda f, x, y, w, r: f'<div class="thumb" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg)"><img src="{(HERE / "png" / f).as_uri()}"></div>'
    if kind == "ig":
        b = (f'<div class="org" style="top:880px"></div>{chip("Guia gratuito")}{logo()}'
             f'<div class="big" style="top:170px;font-size:150px">48 prompts<br>de Claude</div>'
             f'<div class="sub" style="top:450px;font-size:46px">para planejar, criar, anunciar<br>e medir sua mídia.</div>'
             f'{th("p09.png", 700, 560, 300, 7)}{th("p01.png", 560, 600, 300, -4)}'
             f'{tag("12 capítulos", "w", 70, 620, -3, 42)}{tag("PDF grátis", "o", 110, 730, 2, 42)}'
             f'{blk("comente <em>CLAUDE</em>", 960, 60, -2, 74)}'
             f'{pill("que a gente te manda no direct →", 1110, 76, -2, 44)}'
             f'<div class="rod" data-fino style="bottom:40px"><span>@ignit.agency</span><span></span></div>')
        return doc(b, "fr")
    if kind == "tt":
        b = (f'<div class="org" style="top:1150px"></div>'
             f'<div class="chipt" style="top:270px">{"<i></i>Guia gratuito"}</div>'
             f'<div class="logo" style="top:266px">{logo()[18:-6]}</div>'
             f'<div class="big" style="top:400px;font-size:150px">48 prompts<br>de Claude</div>'
             f'<div class="sub" style="top:680px;font-size:46px">para planejar, criar, anunciar<br>e medir sua mídia.</div>'
             f'{th("p09.png", 690, 800, 300, 7)}{th("p01.png", 550, 840, 300, -4)}'
             f'{tag("12 capítulos", "w", 70, 850, -3, 42)}{tag("PDF grátis", "o", 110, 960, 2, 42)}'
             f'{blk("comente <em>CLAUDE</em>", 1240, 60, -2, 74)}'
             f'{pill("que a gente te manda no direct →", 1390, 76, -2, 44)}')
        return doc(b, "fr v")
    # LinkedIn do Cristiano: avatar entra, nome não
    b = (f'<div class="org" style="top:930px"></div>{chip("Material gratuito")}{logo()}'
         f'<div class="big" style="top:170px;font-size:138px">Parei de<br>escrever<br>prompt do<br>zero</div>'
         f'<div class="av" style="right:70px;top:170px;transform:rotate(5deg)"><img src="{AV}"></div>'
         f'<div class="sub" style="top:690px;font-size:42px">Organizei 48 prompts de Claude<br>para marketing em 12 capítulos.</div>'
         f'{th("p05.png", 760, 520, 250, 6)}'
         f'{tag("do briefing ao relatório", "w", 70, 830, -2, 38)}'
         f'{blk("comente <em>CLAUDE</em>", 990, 60, -2, 74)}'
         f'{pill("que eu te envio por mensagem →", 1140, 76, -2, 44)}'
         f'{tag("PDF · 15 páginas", "k", 690, 1175, 4, 36)}')
    return doc(b, "fr")


if __name__ == "__main__":
    paginas = [capa(), como_usar()] + [capitulo(i + 3, c) for i, c in enumerate(CAPS)] + [final()]
    for i, h in enumerate(paginas, 1):
        (OUT / f"p{i:02d}.html").write_text(h, encoding="utf-8")
    if len(sys.argv) > 1 and sys.argv[1] == "capas":
        for k in ("ig", "tt", "li"):
            (OUT / f"capa_{k}.html").write_text(capa_post(k), encoding="utf-8")
    print("ok", len(paginas))
