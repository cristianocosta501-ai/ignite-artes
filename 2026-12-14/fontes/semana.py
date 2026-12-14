"""Peças da semana 14 a 18/12/2026 · LinkedIn pessoal do Cristiano (linguagem 'criador').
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

# =================== 14/12 · Carrossel Google Ads +2,9% (notícia) ===================
NG = "Google Ads · Brasil"; TG = 8
FG = "Fonte: Ajuda do Google Ads (10.12.26) · números ilustrativos"
FAT = '''<div class="pn fat" style="width:560px"><div class="hd"><span>Fatura · janeiro 2027</span><span>ilustrativo</span></div>
<div class="ln"><span>Custos de publicidade</span><b>R$ 10.000,00</b></div>
<div class="ln hl"><span>Ajuste local de preços<br><small>2,9% · linha separada</small></span><b>R$ 290,00</b></div>
<div class="ln"><span>IBS e CBS<br><small>alíquota não definida</small></span><b>R$ ?</b></div>
<div class="ln tt"><span>Total</span><b>R$ 10.290 + ?</b></div></div>'''

b = f"""{org(470)}{chip(NG)}{logo()}
{big("+2,9%", 150, 220, OR)}{big("no Google Ads", 350, 98)}{av(850, 170, 170, 6)}
{sub("a partir de 1º de janeiro de 2027.", 470, 40)}
{ab(FAT, 470, 560, 4, 1.0)}
{tag("conta faturada no Brasil", "w", 62, 600, -3, 34)}{tag("em reais", "k", 110, 684, 2, 38)}
{card('<div><b>R$ 100 viram R$ 102,90</b><small>exemplo do próprio Google</small></div>', 40, 820, -3, 420)}
{blk("a mesma verba compra", 1040, 60, -1.5)}{blk("<em>menos mídia</em> em janeiro", 1118, 76, 1, 54)}
{pill("arrasta para ver o que muda →", 1204, 66, -2, 36)}{dots(1, TG)}"""
w("cg_01", P2(b))

b = f"""{chip(NG)}{logo()}
{big("O que<br>muda", 150, 160)}{sub("Ajuste Local de Preços de Anúncios.", 445, 42)}
{card('<div class="n">2,9%</div><div><b>sobre os custos de publicidade</b><small>leilão e reserva</small></div>', 60, 560, -3, 640)}
{card('<div class="n">01.01</div><div><b>começa em 2027</b><small>vale para janeiro inteiro</small></div>', 120, 720, 2.5, 600)}
{tag("Google Ads", "o", 700, 220, -4, 40)}{tag("Reservas do YouTube", "k", 640, 320, 3, 36)}
{tag("em qualquer país onde o anúncio rode", "w", 300, 890, -2, 30)}
{blk("orçamento de R$ 100", 1040, 60, -1.5)}{blk("é cobrado <em>R$ 102,90</em>", 1118, 76, 1)}
{pill("e quem paga? →", 1204, 66, -2, 36)}{dots(2, TG)}{nxt()}"""
w("cg_02", P2(b))

FL2 = '''<div class="fl"><div class="bx">Faturada no Brasil<small>Google Brasil</small></div><div class="ar">+</div>
<div class="bx">Paga em reais<small>BRL</small></div><div class="ar">=</div><div class="bx on">+2,9%<small>ajuste</small></div></div>'''
b = f"""{org(470)}{chip(NG)}{logo()}
{big("Quem<br>paga", 150, 170)}{sub("A conta faturada pelo Google Brasil, em reais.", 470, 40, "right:120px")}
{ab(FL2, 40, 590, -1.5, .95)}
{tag("excluir país não muda", "w", 62, 820, -3, 36)}{tag("vale onde o anúncio rodar", "k", 140, 910, 2, 34)}
{blk("a regra olha", 1040, 60, -1.5)}{blk("a <em>fatura</em>, não o público", 1118, 76, 1)}
{pill("e aparece de dois jeitos →", 1204, 66, -2, 36)}{dots(3, TG)}{nxt()}"""
w("cg_03", P2(b))

POS = '''<div class="pn fat" style="width:440px"><div class="hd"><span>Pós-pago</span></div>
<div class="ln"><span>Publicidade</span><b>R$ 1.000</b></div><div class="ln hl"><span>Ajuste 2,9%</span><b>R$ 29</b></div>
<div style="font-family:'MO';font-size:16px;color:#6B6E73;margin-top:10px">linha separada no extrato, uma vez por mês</div></div>'''
PRE = '''<div class="pn fat" style="width:440px"><div class="hd"><span>Pré-pago</span></div>
<div class="ln"><span>Saldo pago</span><b>R$ 1.000</b></div><div class="ln hl"><span>Sai do saldo</span><b>− 2,9%</b></div>
<div style="font-family:'MO';font-size:16px;color:#6B6E73;margin-top:10px">o saldo dura menos dias</div></div>'''
b = f"""{chip(NG)}{logo()}
{big("Na fatura", 150, 150)}{sub("Pós-pago e pré-pago veem de jeitos diferentes.", 300, 40, "right:120px")}
{ab(POS, 60, 470, -3)}{ab(PRE, 560, 520, 3)}
{tag("na nota fiscal vem somado ao serviço", "k", 90, 880, -2, 32)}
{blk("ninguém mexe na verba", 1040, 60, -1.5, 54)}{blk("e ela <em>rende menos</em>", 1118, 76, 1)}
{pill("valores ilustrativos →", 1204, 66, -2, 36)}{dots(4, TG)}{nxt()}"""
w("cg_04", P2(b))

b = f"""{org(470)}{chip(NG)}{logo()}
{big("E tem<br>IBS e CBS", 150, 150)}{sub("à parte, sobre o total já com o ajuste.", 430, 42)}
{card('<div class="n">?</div><div><b>alíquota ainda não definida</b><small>segundo o próprio Google</small></div>', 60, 580, -3, 620)}
{card('<div><b>no pré-pago, o imposto entra no valor pago antes</b><small>prever no depósito</small></div>', 120, 740, 2.5, 640)}
{tag("independentes do ajuste", "w", 600, 210, -4, 34)}
{blk("o custo de janeiro", 1040, 60, -1.5)}{blk("ainda tem uma <em>incógnita</em>", 1118, 76, 1, 52)}
{pill("o que eu faria agora →", 1204, 66, -2, 36)}{dots(5, TG)}{nxt()}"""
w("cg_05", P2(b))

CPA = '''<div class="pn" style="width:900px"><div class="hd"><span>Custo por venda · números redondos</span><span>mesma conversão</span></div>
<table class="tb" style="font-size:30px"><tr><th></th><th>dezembro</th><th>janeiro</th></tr>
<tr><td>verba</td><td>R$ 10.000</td><td>R$ 10.000</td></tr>
<tr><td>mídia comprada</td><td>R$ 10.000</td><td>R$ 9.718</td></tr>
<tr><td>vendas</td><td>100</td><td>97</td></tr>
<tr><td>custo por venda</td><td>R$ 100</td><td><span class="mt a">R$ 102,90</span></td></tr></table></div>'''
b = f"""{chip(NG)}{logo()}
{tag("passo 1", "o", 62, 150, -3, 40)}
{big("Refaça o<br>custo por venda", 240, 104)}{sub("aceitável, com a mídia 2,9% mais cara.", 450, 40)}
{ab(CPA, 60, 590, -1.5)}
{blk("a meta de dezembro", 1040, 60, -1.5)}{blk("<em>não serve</em> para janeiro", 1118, 76, 1)}
{pill("e mais três contas →", 1204, 66, -2, 36)}{dots(6, TG)}{nxt()}"""
w("cg_06", P2(b))

CK3 = '''<div class="pn ck" style="width:900px;padding:14px 28px"><div class="hd" style="margin:8px 0 0"><span>Antes de fechar janeiro</span></div>
<div><span class="y">2</span>Separar a linha do ajuste e a dos impostos<em>orçamento</em></div>
<div><span class="y">3</span>No pré-pago, prever que o saldo dura menos<em>caixa</em></div>
<div><span class="y">4</span>Avisar o financeiro antes da 1ª fatura<em>cliente</em></div></div>'''
b = f"""{org(470)}{chip(NG)}{logo()}
{tag("passos 2 a 4", "o", 62, 150, -3, 40)}
{big("Avise antes<br>da fatura", 240, 140)}
{ab(CK3, 60, 560, -1.5)}
{tag("sem surpresa em fevereiro", "k", 560, 900, 3, 34)}
{blk("quem planeja agora", 1040, 60, -1.5)}{blk("não <em>explica depois</em>", 1118, 76, 1)}
{dots(7, TG)}{nxt()}"""
w("cg_07", P2(b))

b = f"""{chip(NG)}{logo()}{av(60, 150, 200, -5)}
{blk("a sua planilha de", 400, 60, -1.5, 66)}{blk("janeiro já considera", 490, 76, 1, 66)}{blk("esse <em>ajuste</em>?", 580, 60, -1, 66)}
{card('<div class="n">A</div><div><b>já considera</b></div>', 60, 730, -3, 400)}
{card('<div class="n">B</div><div><b>ainda não</b></div>', 520, 760, 3, 400)}
{pill("me conta nos comentários →", 940, 66, -2, 44)}
{ft(FG, 90)}{dots(8, TG)}"""
w("cg_08", P2(b, "fr o"))

# =================== 15/12 · Estático Natal loja física (notícia) ===================
LOJA = """<div class="ls"><div class="img"><div class="box"></div></div>
<div class="tx"><span style="color:#6B7280;font-size:9px">Patrocinado · Loja Exemplo</span><b>Presente de Natal pronto para retirar</b></div>
<div class="pr"><span>R$ 299</span><span class="o">10x R$ 29,90</span><span>Pix</span></div>
<div class="stk">Loja Centro · 1,2 km<br><em>em estoque · retire hoje</em></div>
<div class="stk">Aberto até 22h em dezembro</div>
<div class="bt2">Ver rota até a loja</div></div>"""
b = f"""{org(450)}{chip("Natal · Abecs e Datafolha")}{logo()}
{big("63%", 150, 230, OR)}{big("preferem a<br>loja física", 360, 112)}{av(850, 190, 170, 6)}
{phone_(LOJA, 712, 590, 5, 1.12)}
{tag("Pix 51%", "w", 62, 640, -3, 40)}{tag("71% querem parcelar", "k", 100, 728, 2, 38)}
{card('<div class="n">R$ 547</div><div><b>gasto médio</b><small>R$ 503 em 2025</small></div>', 60, 830, -3, 450)}
{blk("leve o anúncio", 1040, 60, -1.5)}{blk("até a <em>loja</em>", 1118, 76, 1)}
{pill("estoque · retirada · parcela →", 1204, 66, -2, 36)}
{ft("Fonte: Abecs/Datafolha, via Mercado&Consumo, 08.12.26 · anúncio ilustrativo")}"""
w("p_natal", P2(b))

# =================== 16/12 · Estático nome de campanha (método) ===================
ANTES = '''<div class="pn nm" style="width:520px"><div class="hd"><span>Antes · ilustrativo</span></div>
<div><i></i><s>Campanha 1 - cópia</s></div><div><i></i><s>teste novo</s></div><div><i class="off"></i><s>BF final final</s></div><div><i></i><s>pmax joão</s></div></div>'''
DEPOIS = '''<div class="pn nm" style="width:620px"><div class="hd"><span>Depois · mesma ordem</span></div>
<div><i></i><em>SRCH</em><em class="a">VENDA</em>MARCA_SP_2612</div><div><i></i><em>SRCH</em><em class="a">VENDA</em>CATEG_SP_2612</div>
<div><i></i><em>PMAX</em><em class="a">VENDA</em>CATALOGO_BR_2611</div><div><i></i><em>META</em><em class="a">LEAD</em>REMKT_BR_2612</div></div>'''
b = f"""{org(470)}{chip("Método · conta organizada")}{logo()}
{big("Nome que<br>se explica", 150, 150)}{av(850, 190, 170, 6)}
{sub("Uma conta bem nomeada se lê sem reunião.", 430, 40)}
{ab(ANTES, 50, 540, -3)}{ab(DEPOIS, 440, 690, 3, .95)}
{tag("canal · objetivo · público · região · data", "k", 560, 560, 3, 26)}
{blk("o relatório deixa de", 1040, 60, -1.5)}{blk("depender da <em>memória</em>", 1118, 76, 1)}
{pill("um filtro separa marca de não marca →", 1204, 66, -2, 34)}
{ft("Nomes e campanhas ilustrativos")}"""
w("p_nomes", P2(b))

# =================== 17/12 · Vídeo Ignite: dashboard que o cliente abre sozinho ===================
DB = '''<div class="pn db" style="width:640px"><div class="hd"><span>Painel de mídia · ilustrativo</span><span>dezembro</span></div>
<div class="kp"><div><small>investido</small><b>R$ 18 mil</b></div><div class="on"><small>vendas</small><b>R$ 96 mil</b></div><div class="on"><small>custo/venda</small><b>R$ 84</b></div></div>
<div class="row"><div class="bx"><small>canal × mês anterior</small><div class="ch">Google<em class="up">+12%</em></div><div class="ch">Meta<em class="dn">−8%</em></div><div class="ch">TikTok<em class="up">+4%</em></div></div>
<div class="bx"><small>o que mudou</small><div class="nt"><b>02.12</b>novo criativo Meta</div><div class="nt"><b>08.12</b>marca −20%</div><div class="nt"><b>14.12</b>frete grátis</div></div></div></div>'''
b = f"""{org(470)}{chip("Ignit Agency · dashboards e B.I.")}{logo()}
{big("O painel<br>que o cliente", 150, 118)}{big("abre sozinho", 375, 100, OR)}{av(870, 150, 150, 6)}
{ab(DB, 400, 540, 3, 1.0)}
{tag("1 · investido e vendas", "w", 40, 560, -3, 30)}{tag("2 · custo por venda", "k", 60, 640, 2, 30)}
{tag("3 · canal × mês", "w", 40, 720, -2, 30)}{tag("4 · o que mudou", "o", 60, 800, 3, 30)}
{blk("4 perguntas,", 1040, 60, -1.5)}{blk("sempre no <em>mesmo lugar</em>", 1118, 76, 1)}
{pill("comente RAIO-X que eu te chamo →", 1204, 66, -2, 34)}
{ft("Painel e números ilustrativos")}"""
w("p_painel", P2(b))

# =================== 18/12 · Carrossel CMais (experiência própria) ===================
NC = "Mídia · cuidado de idosos"; TC = 8
FC = "Resultados reais da CMais · conversa e CRM ilustrativos"
WA = """<div class="wa"><div class="hd2"><i></i>Atendimento · ilustrativo</div><span class="tag2">veio do anúncio</span>
<div class="m r">Oi, minha mãe precisa de acompanhante à noite. Vocês atendem no fim de semana?<small>20:14</small></div>
<div class="m s">Atendemos, sim. Posso te passar as opções de turno?<small>20:16</small></div>
<div class="m r">Pode. Vou ver com meu irmão e te respondo.<small>20:21</small></div>
<span class="tag2">3 dias depois</span>
<div class="m r">Vamos fechar o turno da noite.<small>09:02</small></div></div>"""
b = f"""{org(470)}{chip(NC)}{logo()}
{big("+47%", 150, 220, OR)}{big("contratações", 350, 112)}{av(850, 170, 170, 6)}
{sub("de acompanhantes e enfermeiros de idosos.", 470, 36)}
{phone_(WA, 712, 560, 6, 1.1)}
{tag("+58% em contatos", "w", 62, 600, -3, 40)}{tag("CMais", "k", 120, 690, 2, 40)}
{card('<div><b>contato mostra interesse</b><small>contratação mostra decisão</small></div>', 60, 800, -3, 480)}
{blk("a métrica que importa", 1040, 60, -1.5)}{blk("é a <em>contratação</em>", 1118, 76, 1)}
{pill("arrasta para ver por quê →", 1204, 66, -2, 36)}{dots(1, TC)}"""
w("ccm_01", P2(b))

BARS = '<div class="bars"><div style="height:232px"><b>+58%</b><span>contatos</span></div><div class="o" style="height:188px"><b>+47%</b><span>contratações</span></div></div>'
b = f"""{chip(NC)}{logo()}
{big("Os números", 150, 150)}{sub("Na CMais, os dois cresceram juntos.", 300, 42)}
{ab('<div class="pn" style="width:520px;padding:110px 30px 70px">' + BARS + '</div>', 60, 430, -2)}
{tag("contratação perto do ritmo do contato", "k", 430, 920, -2, 30)}
{tag("resultado real", "o", 700, 470, 4, 38)}
{blk("o crescimento não veio", 1040, 60, -1.5, 54)}{blk("de <em>lead vazio</em>", 1118, 76, 1)}
{pill("na minha leitura →", 1204, 66, -2, 36)}{dots(2, TC)}{nxt()}"""
w("ccm_02", P2(b))

FL3 = '''<div class="fl"><div class="bx">Contato<small>interesse</small></div><div class="ar">→</div>
<div class="bx">Conversa<small>família compara</small></div><div class="ar">→</div><div class="bx on">Contratação<small>decisão</small></div></div>'''
b = f"""{org(470)}{chip(NC)}{logo()}
{big("Contato não<br>é cliente", 150, 134)}{sub("Em cuidado de idosos, a família decide junto.", 430, 40, "right:140px")}
{ab(FL3, 40, 600, -1.5, .98)}
{tag("pesquisa", "w", 62, 830, -3, 38)}{tag("compara", "k", 260, 860, 2, 38)}{tag("conversa com parentes", "w", 470, 830, -2, 34)}
{blk("entre o contato e o fecho", 1040, 60, -1.5, 52)}{blk("há <em>dias</em> de conversa", 1118, 76, 1)}
{pill("e a plataforma não vê isso →", 1204, 66, -2, 36)}{dots(3, TC)}{nxt()}"""
w("ccm_03", P2(b))

CONV2 = '''<div class="pn" style="width:640px;padding:16px 28px"><div class="hd"><span>O que a plataforma recebe · ilustrativo</span></div>
<div class="tg"><div>Formulário enviado<small>sinal de leitura</small></div><div class="sw"></div></div>
<div class="tg"><div>Conversa iniciada<small>sinal de leitura</small></div><div class="sw"></div></div>
<div class="tg"><div>Contratação<small>meta</small></div><div class="sw on"></div></div></div>'''
b = f"""{chip(NC)}{logo()}
{tag("1", "o", 62, 150, -3, 44)}
{big("Contato é<br>sinal", 250, 150)}{sub("e não a meta final.", 530, 42)}
{ab(CONV2, 60, 630, -2, 1.3)}
{tag("ela aprende com o que recebe", "k", 500, 420, 3, 32)}
{blk("só com contato, ela", 1080, 60, -1.5, 52)}{blk("busca quem <em>preenche</em>", 1150, 76, 1, 52)}
{dots(4, TC)}{nxt()}"""
w("ccm_04", P2(b))

CRM = '''<div class="pn" style="width:920px"><div class="hd"><span>CRM · exemplo ilustrativo</span><span>origem do contato</span></div>
<table class="tb"><tr><th>família</th><th>origem</th><th>etapa</th></tr>
<tr><td>Contato 0412</td><td>Google · busca</td><td><span class="mt a">contratou</span></td></tr>
<tr><td>Contato 0413</td><td>Meta · vídeo</td><td><span class="mt">proposta</span></td></tr>
<tr><td>Contato 0414</td><td>Google · busca</td><td><span class="mt a">contratou</span></td></tr>
<tr><td>Contato 0415</td><td>Meta · vídeo</td><td><span class="mt g">sem resposta</span></td></tr></table></div>'''
b = f"""{org(470)}{chip(NC)}{logo()}
{tag("2", "o", 62, 150, -3, 44)}
{big("Origem<br>no CRM", 240, 150)}{sub("Contratação registrada com a campanha que trouxe.", 520, 38, "right:120px")}
{ab(CRM, 60, 620, 1.5)}
{blk("sem a origem, não dá", 1040, 60, -1.5, 54)}{blk("para saber <em>quem fecha</em>", 1118, 76, 1)}
{dots(5, TC)}{nxt()}"""
w("ccm_05", P2(b))

MES = '''<div class="pn" style="width:900px"><div class="hd"><span>Comparação mensal · números de exemplo</span></div>
<table class="tb" style="font-size:28px"><tr><th>mês</th><th>contatos</th><th>contratações</th><th>leitura</th></tr>
<tr><td>A</td><td>+30%</td><td>+28%</td><td><span class="mt a">saudável</span></td></tr>
<tr><td>B</td><td>+40%</td><td>+3%</td><td><span class="mt g">lead vazio</span></td></tr></table></div>'''
b = f"""{chip(NC)}{logo()}
{tag("3", "o", 62, 150, -3, 44)}
{big("Compare<br>os ritmos", 240, 150)}{sub("contato e contratação, todo mês.", 520, 40)}
{ab(MES, 60, 640, -1.5)}
{tag("exemplo ilustrativo", "k", 600, 560, 3, 32)}
{blk("contato subindo sozinho", 1040, 60, -1.5, 54)}{blk("é <em>alerta</em>, não vitória", 1118, 76, 1)}
{dots(6, TC)}{nxt()}"""
w("ccm_06", P2(b))

b = f"""{org(470)}{chip(NC)}{logo()}
{tag("4", "o", 62, 150, -3, 44)}
{big("Verba pelo<br>custo por", 240, 140)}{big("contratação", 480, 120, OR)}
{card('<div><b>custo por contato</b><small>ajuda a ler a campanha</small></div>', 60, 650, -3, 470)}
{card('<div><b>custo por contratação</b><small>decide a verba</small></div><u></u>', 400, 800, 3, 560)}
{blk("a verba segue", 1040, 60, -1.5)}{blk("quem <em>fecha</em>", 1118, 76, 1)}
{dots(7, TC)}{nxt()}"""
w("ccm_07", P2(b))

b = f"""{chip(NC)}{logo()}{av(60, 150, 200, -5)}
{blk("a sua conta sabe", 400, 60, -1.5, 66)}{blk("quantos contatos", 490, 76, 1, 66)}{blk("viram <em>cliente</em>?", 580, 60, -1, 66)}
{card('<div class="n">A</div><div><b>sabe, pelo CRM</b></div>', 60, 730, -3, 420)}
{card('<div class="n">B</div><div><b>só conta contatos</b></div>', 520, 760, 3, 440)}
{pill("me conta nos comentários →", 940, 66, -2, 44)}
{ft(FC, 90)}{dots(8, TC)}"""
w("ccm_08", P2(b, "fr o"))

# =================== Capa do artigo (1920x1080) ===================
IA = '''<div class="pn ia" style="width:700px"><div class="hd"><span>Assistente de IA · ilustrativo</span></div>
<div class="u">qual garrafa térmica de 750 ml vale a pena até R$ 150?</div>
<div class="a"><b>3 opções encontradas</b>Comparei preço, avaliações e prazo de entrega.
<div class="pd o"><i></i>Aura Garrafas · R$ 129<em>4,7 · entrega amanhã</em></div>
<div class="pd"><i></i>Loja Exemplo · R$ 139<em>4,5 · troca 30 dias</em></div></div></div>'''
b = f"""<div class="org" style="left:1180px;top:0;height:auto"></div>{chip("Artigo · IA e varejo")}
<div class="logo" style="right:60px"><span>{RAIO.format(c=OR)}</span>IGNIT AGENCY</div>
{big("A resposta<br>da IA virou<br>prateleira", 170, 120)}{tag("feed · página · avaliações · política", "o", 62, 575, -3, 44)}
{sub("Quem não aparece na resposta não entra na comparação.", 700, 38, "width:980px")}{av(920, 790, 190, 6)}
{blk("a mídia <em>não compra</em> esse espaço sozinha", 860, 60, -1.5, 46)}
{ab(IA, 1150, 300, 2.5, 1.04)}"""
w("art_capa", P2(b, "fr wide"))
print("ok")

# =================== 18/12 · Carrossel Cenp-Meios (tendência) — substitui CMais ===================
NM = "Mercado · compra de mídia"; TM = 8
FM = "Fonte: Painel Cenp-Meios via Propmark, 10.12.26 · telas ilustrativas"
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

b = f"""{org(470)}{chip(NM)}{logo()}
{big("Internet", 150, 170, OR)}{big("passou a TV", 315, 118)}{av(870, 290, 150, 6)}
{sub("na compra de mídia das agências no Brasil.", 470, 36)}
{ab(hb([("Internet", 41.6, "o"), ("TV", 39.5, "k")], 620), 50, 560, -3, 1.1)}
{tag("R$ 21,9 bi", "w", 700, 760, 4, 44)}{tag("+12,8%", "k", 760, 860, -3, 44)}
{blk("41,6% contra 39,5%,", 1040, 60, -1.5)}{blk("de <em>janeiro a setembro</em>", 1118, 76, 1)}
{pill("arrasta para ver o resto →", 1204, 66, -2, 36)}{dots(1, TM)}"""
w("cmd_01", P3(b))

b = f"""{chip(NM)}{logo()}
{big("Os meios", 150, 160)}{sub("Painel Cenp-Meios, 307 agências.", 310, 42)}
{ab(hb([("Internet", 41.6, "o"), ("TV", 39.5, "k"), ("Exterior", 13.4, ""), ("Rádio", 3.6, ""), ("Jornal", 1.3, ""), ("Cinema", 0.3, ""), ("Revista", 0.3, "")]), 60, 430, -1.5)}
{tag("internet: R$ 9,1 bi", "o", 62, 900, -3, 38)}{tag("TV: R$ 8,7 bi", "k", 480, 920, 2, 38)}
{blk("o digital lidera,", 1040, 60, -1.5)}{blk("mas a TV <em>segue perto</em>", 1118, 76, 1)}
{pill("e o total cresceu →", 1204, 66, -2, 36)}{dots(2, TM)}{nxt()}"""
w("cmd_02", P3(b))

b = f"""{org(470)}{chip(NM)}{logo()}
{big("R$ 21,9", 150, 190)}{big("bilhões", 345, 124, OR)}
{sub("comprados por agências em nove meses.", 490, 40)}
{card('<div class="n">+12,8%</div><div><b>de janeiro a setembro</b><small>segundo o painel</small></div>', 60, 580, -3, 560)}
{card('<div class="n">+15,8%</div><div><b>no primeiro semestre</b><small>R$ 13,8 bi</small></div>', 140, 740, 2.5, 560)}
{tag("ano de Copa do Mundo", "w", 640, 600, 4, 34)}
{blk("mais verba no mercado,", 1040, 60, -1.5)}{blk("leilão <em>mais disputado</em>", 1118, 76, 1)}
{pill("mas tem um detalhe →", 1204, 66, -2, 36)}{dots(3, TM)}{nxt()}"""
w("cmd_03", P3(b))

GER = '''<div class="pn gm" style="width:600px"><div class="hd"><span>Gerenciador de anúncios · ilustrativo</span></div>
<div class="t"><span class="on">Campanhas</span><span>Conjuntos</span><span>Anúncios</span></div>
<div class="rw h"><span>campanha</span><span>gasto</span><span>compra</span></div>
<div class="rw"><span>Loja Exemplo · vendas</span><span>R$ 4.200</span><span>direta</span></div>
<div class="rw"><span>Loja Exemplo · remarketing</span><span>R$ 1.300</span><span>direta</span></div>
<div class="rw"><span>Clínica Exemplo · leads</span><span>R$ 900</span><span>direta</span></div></div>'''
b = f"""{chip(NM)}{logo()}
{big("O painel<br>não vê tudo", 150, 128)}{sub("Só mede o que passa por agência.", 430, 42)}
{ab(GER, 60, 560, -2.5)}
{tag("compra direta: fora do painel", "o", 520, 880, 3, 34)}
{tag("Google · Meta · TikTok", "k", 640, 540, -3, 32)}
{blk("a fatia real do digital", 1040, 60, -1.5)}{blk("é <em>maior</em> que 41,6%", 1118, 76, 1)}
{pill("o que eu faria com isso →", 1204, 66, -2, 36)}{dots(4, TM)}{nxt()}"""
w("cmd_04", P3(b))

b = f"""{org(470)}{chip(NM)}{logo()}
{tag("1", "o", 62, 150, -3, 44)}
{big("Conte com<br>leilão caro", 240, 140)}{sub("Mais verba no digital disputa o mesmo usuário.", 520, 38, "right:140px")}
{card('<div><b>CPM e CPC sobem quando a verba cresce</b><small>sem a campanha mudar</small></div>', 60, 650, -3, 620)}
{card('<div><b>meta de custo por venda revista no 1º tri</b><small>e não herdada de 2026</small></div>', 120, 800, 2.5, 640)}
{blk("plano de 2027 com", 1040, 60, -1.5)}{blk("mídia <em>mais cara</em>", 1118, 76, 1)}
{dots(5, TM)}{nxt()}"""
w("cmd_05", P3(b))

CMP = '''<div class="pn" style="width:900px"><div class="hd"><span>Mesma régua para os meios · ilustrativo</span></div>
<table class="tb" style="font-size:28px"><tr><th>meio</th><th>mede</th><th>régua comum</th></tr>
<tr><td>Digital</td><td>clique, venda</td><td><span class="mt a">custo por venda</span></td></tr>
<tr><td>TV</td><td>audiência</td><td><span class="mt a">venda incremental</span></td></tr>
<tr><td>Exterior</td><td>impacto</td><td><span class="mt a">busca de marca na praça</span></td></tr></table></div>'''
b = f"""{chip(NM)}{logo()}
{tag("2", "o", 62, 150, -3, 44)}
{big("Mesma<br>régua", 240, 160)}{sub("TV e digital comparados pelo resultado.", 520, 40)}
{ab(CMP, 60, 640, -1.5)}
{blk("audiência e clique", 1040, 60, -1.5)}{blk("não se <em>comparam</em> direto", 1118, 76, 1)}
{dots(6, TM)}{nxt()}"""
w("cmd_06", P3(b))

MAPA = '<div class="map"><div class="rd" style="left:0;right:0;top:200px;height:16px"></div><div class="rd" style="top:0;bottom:0;left:300px;width:14px"></div><div class="ci"></div><div class="pin"></div><div class="lb">praça com painel · ilustrativo</div></div>'
b = f"""{org(470)}{chip(NM)}{logo()}
{tag("3", "o", 62, 150, -3, 44)}
{big("Teste o<br>incremento", 240, 140)}{sub("Onde não dá para medir por clique.", 520, 40)}
{ab(MAPA, 60, 600, -2.5, .9)}
{card('<div><b>praça com mídia × praça sem</b><small>busca de marca e venda</small></div>', 560, 700, 3, 460)}
{blk("verba que não se mede", 1040, 60, -1.5, 54)}{blk("por venda pede <em>teste</em>", 1118, 76, 1, 54)}
{dots(7, TM)}{nxt()}"""
w("cmd_07", P3(b))

b = f"""{chip(NM)}{logo()}{av(60, 150, 200, -5)}
{blk("a sua verba de 2027", 400, 60, -1.5, 66)}{blk("já está dividida", 490, 76, 1, 66)}{blk("<em>por meio</em>?", 580, 60, -1, 66)}
{card('<div class="n">A</div><div><b>já dividi pelo resultado</b></div>', 60, 730, -3, 440)}
{card('<div class="n">B</div><div><b>repete 2026</b></div>', 540, 760, 3, 400)}
{pill("me conta nos comentários →", 940, 66, -2, 44)}
{ft(FM, 90)}{dots(8, TM)}"""
w("cmd_08", P3(b, "fr o"))
print("ok cmd")
