"""Peças da semana 04 a 08/01/2027 · LinkedIn pessoal do Cristiano (linguagem criador). Sem cases: tendências e novidades.
Uso: python3 semana.py (gera html/; render em build.sh)"""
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

def linhas(w_=560, h_=220, a=None, b=None, la="tráfego orgânico", lb="interesse de busca"):
    a = a or [80, 78, 82, 79, 70, 62, 58, 55]
    b = b or [70, 71, 72, 70, 69, 70, 68, 69]
    def pts(v): return " ".join(f"{20 + i * (w_ - 40) / (len(v) - 1):.0f},{h_ - 20 - (x - 40) / 50 * (h_ - 50):.0f}" for i, x in enumerate(v))
    return (f'<svg class="lc" width="{w_}" height="{h_}" viewBox="0 0 {w_} {h_}">'
            + (f'<polyline points="{pts(b)}" fill="none" stroke="#141518" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="2 12"/>' if lb else '') +
            f'<polyline points="{pts(a)}" fill="none" stroke="#D9480F" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>'
            f'<div style="display:flex;gap:24px;font-family:MO;font-size:15px;letter-spacing:.06em;text-transform:uppercase;color:#6B6E73;margin-top:6px">'
            f'<span style="color:#D9480F">━ {la}</span>' + (f'<span>┅ {lb}</span>' if lb else '') + '</div>')


X6 = """
.yt{height:calc(100% - 40px);background:#0F0F0F;color:#fff;font-family:"IT";display:flex;flex-direction:column}
.yt .vd{height:190px;background:linear-gradient(160deg,#3A3D42,#1C1D20);position:relative;display:grid;place-items:center}
.yt .vd .bt{width:64px;height:120px;border-radius:14px 14px 10px 10px;background:#D9480F;box-shadow:inset -10px 0 0 rgba(0,0,0,.18)}
.yt .vd .ad{position:absolute;left:10px;bottom:10px;background:#FACC15;color:#111;font-size:10px;font-weight:700;border-radius:4px;padding:2px 6px}
.yt .vd .bar{position:absolute;left:0;right:0;bottom:0;height:4px;background:#555}.yt .vd .bar i{display:block;width:38%;height:100%;background:#FACC15}
.yt .inf{padding:10px 12px;font-size:12px}.yt .inf b{display:block;font-size:13px}.yt .inf span{color:#AAA;font-size:10.5px}
.yt .buy{margin:6px 12px;background:#fff;color:#111;border-radius:999px;text-align:center;padding:9px;font-weight:700;font-size:13px}
.yt .sheet{margin-top:auto;background:#fff;color:#111;border-radius:18px 18px 0 0;padding:12px 14px;font-size:11.5px}
.yt .sheet .h{width:40px;height:4px;border-radius:2px;background:#CCC;margin:0 auto 10px}
.yt .sheet .ln{display:flex;justify-content:space-between;padding:4px 0;border-bottom:1px solid #EEE}
.yt .sheet .gp{margin-top:10px;background:#111;color:#fff;border-radius:999px;text-align:center;padding:9px;font-weight:700}
.big3{font-family:"ID";font-weight:700;font-size:86px;letter-spacing:-.05em;line-height:1}
"""
def P6(body, cls="fr"): return P(body, X2 + X3 + X4 + X5 + X6, cls)

# =================== 04/01 · Carrossel: o Gemini já mexe na verba (notícia) ===================
NG = "Google Ads · Gemini"; TG = 8
FG = "Fontes: Ajuda do Google Ads e The Keyword, 29.12.26 · telas ilustrativas"
GCH = '''<div class="pn ia" style="width:620px"><div class="hd"><span>Gemini · ilustrativo</span><span>conta conectada</span></div>
<div class="u">Pausa a campanha Verão e sobe a Busca para R$ 300 por dia.</div>
<div class="a"><b>Gemini</b>Vou fazer duas mudanças: pausar "Verão" e mudar o orçamento diário de "Busca" de R$ 200 para R$ 300.</div>
<div class="pd o"><i></i><div><b>Confirmar mudanças?</b></div><em>confirmar</em></div></div>'''
b = f"""{org(470)}{chip(NG)}{logo()}
{big("A IA já mexe", 150, 132)}{big("na verba", 290, 132, OR)}{av(870, 300, 150, 6)}
{ab(GCH, 400, 470, 3, .92)}
{tag("pausa campanha", "w", 50, 560, -3, 38)}{tag("muda orçamento", "k", 70, 650, 2, 38)}{tag("com confirmação", "o", 50, 740, -2, 34)}
{blk("o Gemini pausa campanha", 1040, 60, -1.5, 52)}{blk("e muda o <em>orçamento</em>", 1118, 76, 1)}
{pill("arrasta para ver quem pode →", 1204, 66, -2, 36)}{dots(1, TG)}"""
w("gem_01", P6(b))

FAZ = '''<div class="pn ex" style="width:820px"><div class="hd"><span>O que o Gemini faz na conta</span></div>
<div><em class="x">edita</em>pausa ou retoma campanha</div>
<div><em class="x">edita</em>muda o orçamento diário</div>
<div><em class="n">lê</em>resume desempenho e explica por que algo não roda</div>
<div><em class="s">aviso</em>as ações "variam por conta e podem mudar"</div></div>'''
b = f"""{chip(NG)}{logo()}
{big("O que<br>mudou", 150, 160)}{sub("O chat do Gemini conversa com a conta do Google Ads.", 470, 38, "right:120px")}
{ab(FAZ, 60, 600, -2)}
{tag("em contas elegíveis", "k", 600, 540, 4, 32)}
{blk("a verba pode mudar", 1040, 60, -1.5)}{blk("<em>fora</em> do Google Ads", 1118, 76, 1)}
{pill("e quem pode usar →", 1204, 66, -2, 36)}{dots(2, TG)}{nxt()}"""
w("gem_02", P6(b))

QUEM = '''<div class="pn ex" style="width:840px"><div class="hd"><span>Quem pode usar</span></div>
<div><em class="s">sim</em>conta Google pessoal ligada ao Google Ads</div>
<div><em class="n">não</em>conta de trabalho ou de escola</div>
<div><em class="s">edita</em>acesso padrão ou de administrador</div>
<div><em class="n">só lê</em>acesso somente leitura</div></div>'''
b = f"""{org(470)}{chip(NG)}{logo()}
{big("Quem<br>pode", 150, 160)}
{ab(QUEM, 60, 560, 1.5)}
{tag("em inglês, por enquanto", "w", 420, 920, -3, 32)}
{blk("o acesso à conta", 1040, 60, -1.5)}{blk("vira acesso à <em>verba</em>", 1118, 76, 1)}
{pill("e o que fica registrado →", 1204, 66, -2, 36)}{dots(3, TG)}{nxt()}"""
w("gem_03", P6(b))

CONF = '''<div class="pn" style="width:720px;padding:26px 30px"><div class="tl"><div>pedido no chat<small>em linguagem comum</small></div>
<div class="o">confirmação<small>o Gemini lista o que vai mudar</small></div><div>histórico de alterações<small>a mudança aparece em Campanhas</small></div>
<div class="q">desconectar<small>não desfaz o que foi confirmado</small></div></div></div>'''
b = f"""{chip(NG)}{logo()}
{big("Confirmou,<br>valeu", 150, 160)}
{ab(CONF, 60, 520, -2)}
{tag("um clique por mudança", "o", 600, 560, 4, 32)}
{blk("a confirmação é sua,", 1040, 60, -1.5)}{blk("a <em>responsabilidade</em> também", 1118, 64, 1)}
{pill("o que eu faria →", 1204, 66, -2, 36)}{dots(4, TG)}{nxt()}"""
w("gem_04", P6(b))

ACE = '''<div class="pn" style="width:820px"><div class="hd"><span>Acessos da conta · ilustrativo</span><span>revisão</span></div>
<table class="tb"><tr><th>pessoa</th><th>nível</th><th>ação</th></tr>
<tr><td>gestor de mídia</td><td>administrador</td><td><span class="mt g">manter</span></td></tr>
<tr><td>analista</td><td>padrão</td><td><span class="mt a">revisar</span></td></tr>
<tr><td>ex-fornecedor</td><td>padrão</td><td><span class="mt">remover</span></td></tr>
<tr><td>diretoria</td><td>somente leitura</td><td><span class="mt g">manter</span></td></tr></table></div>'''
b = f"""{org(470)}{chip(NG)}{logo()}
{tag("passo 1", "o", 62, 150, -3, 40)}
{big("Revise<br>acessos", 240, 140)}{sub("Antes de alguém conectar o Gemini.", 540, 38)}
{ab(ACE, 60, 620, 1.5)}
{blk("quem edita a conta", 1040, 60, -1.5)}{blk("edita <em>pelo chat</em>", 1118, 76, 1)}
{dots(5, TG)}{nxt()}"""
w("gem_05", P6(b))

REG = '''<div class="pn chk" style="width:800px"><div class="hd"><span>Regra de confirmação · exemplo ilustrativo</span></div>
<div><i class="v"></i>ajuste de até 20% no orçamento: o gestor confirma</div>
<div><i class="v"></i>acima disso: combinado com o cliente antes</div>
<div><i></i>pausar campanha que vende: nunca só pelo chat</div></div>'''
b = f"""{chip(NG)}{logo()}
{tag("passo 2", "o", 62, 150, -3, 40)}
{big("Escreva<br>a regra", 240, 140)}{sub("Quem confirma o quê, antes do primeiro pedido.", 540, 38)}
{ab(REG, 60, 640, -1.5)}
{tag("limites são exemplo", "w", 640, 900, 3, 30)}
{blk("regra combinada", 1040, 60, -1.5)}{blk("evita <em>susto</em> na fatura", 1118, 76, 1)}
{dots(6, TG)}{nxt()}"""
w("gem_06", P6(b))

HIS = '''<div class="pn" style="width:860px"><div class="hd"><span>Histórico de alterações · ilustrativo</span><span>semana</span></div>
<table class="tb" style="font-size:24px"><tr><th>dia</th><th>mudança</th><th>quem</th></tr>
<tr><td>seg</td><td>Busca: R$ 200 → R$ 300/dia</td><td>analista</td></tr>
<tr><td>qua</td><td>Verão: pausada</td><td>analista</td></tr>
<tr><td>sex</td><td>Verão: retomada</td><td><b style="color:#D9480F">?</b></td></tr></table></div>'''
b = f"""{org(470)}{chip(NG)}{logo()}
{tag("passo 3", "o", 62, 150, -3, 40)}
{big("Leia o<br>histórico", 240, 140)}{sub("Toda semana: quem pediu cada mudança?", 540, 38)}
{ab(HIS, 60, 620, 2)}
{blk("segunda-feira:", 1040, 60, -1.5)}{blk("abra o <em>histórico</em>", 1118, 76, 1)}
{dots(7, TG)}{nxt()}"""
w("gem_07", P6(b))

b = f"""{chip(NG)}{logo()}{av(60, 150, 200, -5)}
{blk("quem pode mexer", 400, 60, -1.5, 66)}{blk("na verba da sua conta", 490, 76, 1, 66)}{blk(" pelo chat?", 580, 60, -1, 66)}
{card('<div class="n">A</div><div><b>só o gestor</b></div>', 60, 730, -3, 400)}
{card('<div class="n">B</div><div><b>ainda não pensei</b></div>', 520, 760, 3, 400)}
{pill("me conta nos comentários →", 940, 66, -2, 44)}
{ft(FG, 90)}{dots(8, TG)}"""
w("gem_08", P6(b, "fr o"))

# =================== 05/01 · Estático: mais pedidos, pedido menor (notícia) ===================
NQ = '''<div class="pn rc"><div class="hd"><span>E-commerce · 1 a 16/12</span><span>x 2025</span></div>
<div class="ln"><span>pedidos</span><b class="o">+34,2%</b></div><div class="ln"><span>faturamento</span><b>+14,8%</b></div>
<div class="ln"><span>valor por produto</span><b>−5,8%</b></div></div>'''
MC2 = '''<div class="pn rc" style="width:380px"><div class="hd"><span>a minha conta</span></div>
<div class="ln"><span>faturamento<br>por pedido</span><b class="o">≈ −14%</b></div></div>'''
b = f"""{org(450)}{chip("E-commerce · dezembro")}{logo()}
{big("Mais pedidos,", 150, 128)}{big("pedido menor", 290, 128, OR)}{av(870, 440, 150, 6)}
{ab(NQ, 50, 520, -3)}{ab(MC2, 600, 640, 4)}
{tag("projeção: R$ 39,8 bi no mês", "w", 90, 900, -3, 32)}{tag("Confi/Neotrust", "k", 650, 920, 3, 32)}
{blk("ROAS sozinho", 1040, 60, -1.5)}{blk("<em>esconde</em> o pedido", 1118, 76, 1)}
{pill("olhe o custo por pedido →", 1204, 66, -2, 36)}
{ft("Fonte: Mercado & Consumo, 28.12.26 (Confi/Neotrust) · por pedido: conta minha")}"""
w("p_pedidos", P6(b))

# =================== 06/01 · Vídeo: termos de pesquisa em 10 minutos (método) ===================
TT = '''<div class="pn" style="width:920px"><div class="hd"><span>Termos de pesquisa · 7 dias · ilustrativo</span><span>ordem: custo</span></div>
<table class="tb" style="font-size:23px"><tr><th>termo</th><th>custo</th><th>conv.</th><th>ação</th></tr>
<tr><td>curso de inglês online</td><td>R$ 410</td><td>12</td><td><span class="mt g">manter</span></td></tr>
<tr><td>curso de inglês grátis</td><td>R$ 260</td><td>0</td><td><span class="mt">negativar</span></td></tr>
<tr><td>inglês para viagem</td><td>R$ 95</td><td>3</td><td><span class="mt a">virar palavra</span></td></tr>
<tr><td>vaga professor de inglês</td><td>R$ 70</td><td>0</td><td><span class="mt">negativar</span></td></tr></table></div>'''
b = f"""{org(470)}{chip("Método · toda segunda")}{logo()}
{big("Termos em", 150, 140)}{big("10 minutos", 290, 140, OR)}{av(880, 345, 150, 6)}
{ab(TT, 50, 520, -2, .96)}
{tag("1 · ordene por custo", "k", 60, 880, -2, 30)}{tag("2 · sem conversão", "w", 420, 900, 3, 30)}{tag("3 · negative", "o", 760, 870, -3, 30)}
{blk("a verba vaza primeiro", 1040, 60, -1.5, 52)}{blk("nos <em>termos</em>", 1118, 76, 1)}
{pill("e o que vende vira palavra-chave →", 1204, 66, -2, 32)}
{ft("Relatório ilustrativo", 28)}"""
w("p_termos", P6(b))

# =================== 07/01 · Estático Ignite: criação e mídia na mesma mesa ===================
CR = '''<div class="pn" style="width:760px"><div class="hd"><span>Criativos da semana · ilustrativo</span><span>custo por venda</span></div>
<table class="tb" style="font-size:24px"><tr><th>peça</th><th>custo por venda</th><th>próximo passo</th></tr>
<tr><td>vídeo A</td><td>R$ 74</td><td><span class="mt g">escalar</span></td></tr>
<tr><td>estático B</td><td>R$ 118</td><td><span class="mt a">novo gancho</span></td></tr>
<tr><td>carrossel C</td><td>R$ 160</td><td><span class="mt">sair do ar</span></td></tr></table></div>'''
b = f"""{org(470)}{chip("Ignit Agency · performance e criação")}{logo()}
{big("Criação e mídia", 150, 118)}{big("na mesma mesa", 285, 118, OR)}{av(880, 850, 150, 6)}
{ab(CR, 50, 530, -2)}
{tag("77% dizem: separar rende menos", "k", 90, 880, 3, 32)}
{blk("o próximo criativo nasce", 1040, 60, -1.5, 52)}{blk("do <em>custo por venda</em>", 1118, 76, 1)}
{pill("comente RAIO-X que eu te chamo →", 1204, 66, -2, 34)}
{ft("Pesquisa: Tag (Dentsu), via Propmark, 24.12.26 · tabela ilustrativa")}"""
w("p_mesa", P6(b))

# =================== 08/01 · Carrossel: comprar sem sair do anúncio do YouTube (notícia) ===================
NY = "YouTube · anúncio com checkout"; TY = 8
FY = "Fontes: Google (10.12.26) e PPC Land (15.12.26) · telas ilustrativas"
YT = '''<div class="yt"><div class="vd"><div class="bt"></div><span class="ad">Patrocinado</span><div class="bar"><i></i></div></div>
<div class="inf"><b>Garrafa Aura 750 ml</b><span>Aura Garrafas · ilustrativo</span></div><div class="buy">Comprar</div>
<div class="sheet"><div class="h"></div><div class="ln"><span>Garrafa 750 ml</span><b>US$ 29</b></div><div class="ln"><span>frete</span><b>grátis</b></div><div class="gp">Pagar com Google Pay</div></div></div>'''
b = f"""{org(470)}{chip(NY)}{logo()}
{big("Comprou", 150, 150)}{big("no anúncio", 300, 150, OR)}{av(60, 830, 150, -5)}
{phone_(YT, 600, 440, 5, 1.2)}
{tag("só nos EUA", "k", 70, 560, -3, 40)}{tag("Demand Gen e PMax", "w", 90, 650, 2, 36)}{tag("celular e TV", "o", 70, 740, -2, 36)}
{blk("o checkout entrou", 1040, 60, -1.5)}{blk("no <em>anúncio</em>", 1118, 76, 1)}
{pill("arrasta para ver o que muda →", 1204, 66, -2, 36)}{dots(1, TY)}"""
w("yt_01", P6(b))

TLY = '''<div class="pn" style="width:720px;padding:26px 30px"><div class="tl"><div>10.12<small>Google anuncia o checkout nos anúncios</small></div>
<div class="o">EUA<small>disponível a partir daquela semana</small></div><div class="q">outros países<small>sem data publicada</small></div></div></div>'''
b = f"""{chip(NY)}{logo()}
{big("O que<br>mudou", 150, 160)}{sub("A pessoa compra sem ir para o site da loja.", 470, 38, "right:120px")}
{ab(TLY, 60, 600, -2)}
{tag("a loja segue como vendedora", "k", 520, 560, 4, 30)}
{blk("o anúncio vira", 1040, 60, -1.5)}{blk("a <em>vitrine</em> e o caixa", 1118, 76, 1)}
{pill("e onde aparece →", 1204, 66, -2, 36)}{dots(2, TY)}{nxt()}"""
w("yt_02", P6(b))

ONY = '''<div class="pn ex" style="width:800px"><div class="hd"><span>Onde o botão aparece</span></div>
<div><em class="x">campanha</em>Demand Gen e Performance Max</div>
<div><em class="n">compra</em>pelo Google Ads ou pelo Display & Video 360</div>
<div><em class="n">tela</em>celular e TV conectada</div>
<div><em class="s">TV</em>só produto físico sem variação de cor ou tamanho</div></div>'''
b = f"""{org(470)}{chip(NY)}{logo()}
{big("Onde<br>aparece", 150, 160)}
{ab(ONY, 60, 560, 1.5)}
{blk("a compra acontece", 1040, 60, -1.5)}{blk("até no <em>sofá</em>", 1118, 76, 1)}
{pill("e o que a loja precisa →", 1204, 66, -2, 36)}{dots(3, TY)}{nxt()}"""
w("yt_03", P6(b))

PRE = '''<div class="pn chk" style="width:820px"><div class="hd"><span>O que a loja precisa</span></div>
<div><i class="v"></i>feed de produtos ativo no Merchant Center</div>
<div><i class="v"></i>entrada no Universal Commerce Protocol (UCP)</div>
<div><i class="v"></i>produto marcado como elegível ao checkout</div>
<div><i class="v"></i>pagamento pelo Google Pay</div></div>'''
b = f"""{chip(NY)}{logo()}
{big("Tudo sai<br>do feed", 150, 160)}
{ab(PRE, 60, 520, -2)}
{tag("Shopify, BigCommerce, Salesforce, Stripe", "o", 120, 900, 3, 28)}
{blk("sem feed em ordem,", 1040, 60, -1.5)}{blk("<em>não</em> tem botão", 1118, 76, 1)}
{pill("e o que ninguém disse →", 1204, 66, -2, 36)}{dots(4, TY)}{nxt()}"""
w("yt_04", P6(b))

NAO = '''<div class="pn ex" style="width:800px"><div class="hd"><span>O que o Google não divulgou</span></div>
<div><em class="n">?</em>se existe taxa sobre a venda</div>
<div><em class="n">?</em>resultado de quem já usa</div>
<div><em class="x">?</em>como a compra aparece na conversão</div></div>'''
b = f"""{org(470)}{chip(NY)}{logo()}
{big("Ainda<br>sem resposta", 150, 150)}
{ab(NAO, 60, 640, 1.5)}
{blk("sem saber como mede,", 1040, 60, -1.5)}{blk("<em>não</em> compare com o site", 1118, 70, 1)}
{pill("o que eu faria →", 1204, 66, -2, 36)}{dots(5, TY)}{nxt()}"""
w("yt_05", P6(b))

FD = '''<div class="pn" style="width:860px"><div class="hd"><span>Feed · conferência · ilustrativo</span><span>Merchant Center</span></div>
<table class="tb" style="font-size:24px"><tr><th>item</th><th>no feed</th><th>na página</th></tr>
<tr><td>preço</td><td>R$ 129</td><td><b style="color:#D9480F">R$ 139</b></td></tr>
<tr><td>estoque</td><td>em estoque</td><td>em estoque</td></tr>
<tr><td>frete</td><td>grátis</td><td><b style="color:#D9480F">R$ 19</b></td></tr>
<tr><td>título</td><td>Garrafa 750 ml</td><td>Garrafa 750 ml</td></tr></table></div>'''
b = f"""{chip(NY)}{logo()}
{tag("passo 1", "o", 62, 150, -3, 40)}
{big("Arrume<br>o feed", 240, 140)}{sub("Preço, frete e estoque iguais aos da página.", 540, 38)}
{ab(FD, 60, 620, -1.5)}
{blk("o feed vira", 1040, 60, -1.5)}{blk("a sua <em>vitrine</em>", 1118, 76, 1)}
{dots(6, TY)}{nxt()}"""
w("yt_06", P6(b))

P2Y = '''<div class="pn ex" style="width:840px"><div class="hd"><span>Passos 2 e 3</span></div>
<div><span class="nb o">2</span>pergunte à sua plataforma de loja se ela vai ter o UCP</div>
<div><span class="nb o">3</span>quando chegar, venda do anúncio em linha própria no painel</div></div>'''
b = f"""{org(470)}{chip(NY)}{logo()}
{tag("passos 2 e 3", "o", 62, 150, -3, 40)}
{big("Prepare a casa", 240, 136)}
{ab(P2Y, 60, 520, 1.5)}
{tag("no Brasil, ainda sem data", "k", 480, 860, -3, 32)}
{blk("venda nova pede", 1040, 60, -1.5)}{blk("<em>leitura</em> separada", 1118, 76, 1)}
{dots(7, TY)}{nxt()}"""
w("yt_07", P6(b))

b = f"""{chip(NY)}{logo()}{av(60, 150, 200, -5)}
{blk("você compraria", 400, 60, -1.5, 66)}{blk("sem sair", 490, 76, 1, 66)}{blk(" do anúncio?", 580, 60, -1, 66)}
{card('<div class="n">A</div><div><b>compraria</b></div>', 60, 730, -3, 400)}
{card('<div class="n">B</div><div><b>prefiro o site</b></div>', 520, 760, 3, 400)}
{pill("me conta nos comentários →", 940, 66, -2, 44)}
{ft(FY, 90)}{dots(8, TY)}"""
w("yt_08", P6(b, "fr o"))

# =================== Capa do artigo (1920x1080) ===================
CP = '''<div class="pn chk" style="width:720px"><div class="hd"><span>Conta pequena · até R$ 3 mil por mês · ilustrativo</span></div>
<div><i class="v"></i>um canal, onde a procura já existe</div>
<div><i class="v"></i>uma conversão, a mais perto da venda</div>
<div><i class="v"></i>uma rotina de 30 minutos por semana</div>
<div><i></i>o segundo canal, só depois de 90 dias</div></div>'''
b = f"""<div class="org" style="left:1180px;top:0;height:auto"></div>{chip("Artigo · opinião")}
<div class="logo" style="right:60px"><span>{RAIO.format(c=OR)}</span>IGNIT AGENCY</div>
{big("Conta pequena<br>em 2027", 170, 120)}{tag("por onde eu começaria", "o", 62, 450, -3, 44)}
{sub("Com pouca verba, a primeira decisão é o que não fazer.", 580, 38, "width:1000px")}{av(920, 760, 190, 6)}
{blk("menos frente, <em>mais</em> leitura", 860, 60, -1.5, 46)}
{ab(CP, 1150, 330, 2.5, 1.04)}"""
w("art_capa", P6(b, "fr wide"))
