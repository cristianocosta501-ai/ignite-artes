"""Peças da semana 28/12/2026 a 01/01/2027 · LinkedIn pessoal do Cristiano (linguagem 'criador').
Sem cases desde 14/12/2026: tendências e novidades do marketing.
Uso: python3 semana.py  (gera html/ ao lado; render feito por build.sh)"""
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

# =================== 28/12 · Carrossel GA4 + Google Trends (notícia + método) ===================
NG = "Google Analytics · novidade"; TG = 8
FG = "Fontes: blog do Google e PPC Land, 21.12.26 · telas e números ilustrativos"
CHAT = f'''<div class="pn ia" style="width:600px"><div class="hd"><span>Ask Advisor · ilustrativo</span><span>beta</span></div>
<div class="u">A busca pela minha categoria caiu junto com o tráfego orgânico?</div>
<div class="a"><b>resposta com Google Trends</b>{linhas(520, 190)}</div></div>'''
b = f"""{org(470)}{chip(NG)}{logo()}
{big("O tráfego caiu", 150, 124)}{big("ou a procura?", 290, 124, OR)}{av(90, 820, 150, -5)}
{ab(CHAT, 420, 470, 3, .95)}
{tag("Ask Advisor", "w", 62, 560, -3, 40)}{tag("Google Trends", "k", 90, 650, 2, 40)}{tag("beta em inglês", "o", 62, 740, -2, 36)}
{blk("o assistente do GA4", 1040, 60, -1.5)}{blk("agora olha o <em>Trends</em>", 1118, 76, 1)}
{pill("arrasta para ver como usar →", 1204, 66, -2, 36)}{dots(1, TG)}"""
w("gat_01", P5(b))

TLG = '''<div class="pn" style="width:720px;padding:26px 30px"><div class="tl"><div>09.12<small>perguntas sobre o Trends na Central de Ajuda</small></div>
<div class="o">21.12<small>Google anuncia no blog</small></div><div class="q">outros idiomas<small>sem data, segundo o Google</small></div></div></div>'''
b = f"""{chip(NG)}{logo()}
{big("O que<br>mudou", 150, 160)}{sub("O assistente cruza o seu tráfego com a procura no Google.", 470, 38, "right:120px")}
{ab(TLG, 60, 600, -2)}
{tag("só propriedade em inglês", "k", 560, 560, 4, 32)}
{blk("por enquanto, só", 1040, 60, -1.5)}{blk("em <em>inglês</em> e em beta", 1118, 76, 1)}
{pill("e onde ele aparece →", 1204, 66, -2, 36)}{dots(2, TG)}{nxt()}"""
w("gat_02", P5(b))

ONDE = '''<div class="pn ex" style="width:760px"><div class="hd"><span>Onde abrir o Ask Advisor</span></div>
<div><span class="nb o">1</span>ícone no canto superior direito da propriedade</div>
<div><span class="nb">2</span>caixa de pesquisa do Analytics</div>
<div><span class="nb">3</span>ícone que aparece sobre um gráfico compatível</div></div>'''
b = f"""{org(470)}{chip(NG)}{logo()}
{big("Onde<br>aparece", 150, 160)}
{ab(ONDE, 60, 560, 1.5)}
{tag("não aparece ao personalizar relatório", "w", 300, 880, -3, 30)}
{blk("três portas para", 1040, 60, -1.5)}{blk("a mesma <em>pergunta</em>", 1118, 76, 1)}
{pill("antes, um cuidado →", 1204, 66, -2, 36)}{dots(3, TG)}{nxt()}"""
w("gat_03", P5(b))

CUID = '''<div class="pn ex" style="width:780px"><div class="hd"><span>O que o Trends mostra</span></div>
<div><em class="x">índice</em>de 0 a 100, a partir de uma amostra</div>
<div><em class="n">zero</em>termo com pouca busca aparece como zero</div>
<div><em class="n">não é visita</em>procura em alta não garante clique no seu site</div></div>'''
b = f"""{chip(NG)}{logo()}
{big("Não é<br>volume", 150, 170)}{sub("O Google avisa que o assistente pode errar.", 500, 38)}
{ab(CUID, 60, 600, -2)}
{tag("nicho pequeno some", "o", 620, 900, 4, 36)}
{blk("o Trends compara", 1040, 60, -1.5)}{blk("<em>tendência</em>, não tamanho", 1118, 76, 1)}
{pill("o que eu faria →", 1204, 66, -2, 36)}{dots(4, TG)}{nxt()}"""
w("gat_04", P5(b))

MC = '''<div class="pn" style="width:700px"><div class="hd"><span>Termos · ilustrativo</span><span>tipo</span></div>
<table class="tb"><tr><td>garrafa térmica</td><td><span class="mt a">categoria</span></td></tr>
<tr><td>garrafa térmica 750 ml</td><td><span class="mt a">categoria</span></td></tr>
<tr><td>aura garrafas</td><td><span class="mt">marca</span></td></tr></table></div>'''
b = f"""{org(470)}{chip(NG)}{logo()}
{tag("passo 1", "o", 62, 150, -3, 40)}
{big("Marca à parte", 240, 150)}{sub("Compare o tráfego com a procura da categoria.", 500, 38)}
{ab(MC, 60, 620, 1.5)}
{blk("a procura pela marca", 1040, 60, -1.5)}{blk("depende <em>de você</em>", 1118, 76, 1)}
{dots(5, TG)}{nxt()}"""
w("gat_05", P5(b))

AA = '''<div class="pn" style="width:820px"><div class="hd"><span>Ano contra ano · ilustrativo</span><span>novembro</span></div>
<table class="tb"><tr><th></th><th>2025</th><th>2026</th></tr>
<tr><td>tráfego orgânico</td><td>100</td><td><b style="color:#D9480F">81</b></td></tr>
<tr><td>interesse de busca</td><td>72</td><td>70</td></tr></table></div>'''
b = f"""{chip(NG)}{logo()}
{tag("passo 2", "o", 62, 150, -3, 40)}
{big("Mesmo mês,", 240, 150)}{big("outro ano", 390, 120, OR)}
{ab(AA, 60, 620, -1.5)}
{tag("procura igual, tráfego menor", "k", 380, 900, 3, 32)}
{blk("se a procura ficou,", 1040, 60, -1.5)}{blk("o problema é <em>do site</em>", 1118, 76, 1)}
{dots(6, TG)}{nxt()}"""
w("gat_06", P5(b))

MAN = f'''<div class="pn" style="width:640px"><div class="hd"><span>Google Trends · ilustrativo</span><span>12 meses</span></div>{linhas(580, 200, [60, 64, 70, 66, 62, 75, 90, 72, 66, 70, 82, 95], [50] * 12, "categoria", "")}</div>'''
b = f"""{org(470)}{chip(NG)}{logo()}
{tag("passo 3", "o", 62, 150, -3, 40)}
{big("Faça à mão", 240, 160)}{sub("Propriedade em português ainda não tem o recurso.", 500, 38, "right:120px")}
{ab(MAN, 60, 610, 2)}
{tag("abra o Trends ao lado do GA4", "w", 600, 900, -3, 30)}
{blk("dez minutos de Trends", 1040, 60, -1.5)}{blk("evitam meia reunião ", 1118, 76, 1)}
{dots(7, TG)}{nxt()}"""
w("gat_07", P5(b))

b = f"""{chip(NG)}{logo()}{av(60, 150, 200, -5)}
{blk("quando o tráfego cai,", 400, 60, -1.5, 66)}{blk("você olha a procura", 490, 76, 1, 66)}{blk(" antes de mexer?", 580, 60, -1, 66)}
{card('<div class="n">A</div><div><b>olho o Trends</b></div>', 60, 730, -3, 400)}
{card('<div class="n">B</div><div><b>ainda não</b></div>', 520, 760, 3, 400)}
{pill("me conta nos comentários →", 940, 66, -2, 44)}
{ft(FG, 90)}{dots(8, TG)}"""
w("gat_08", P5(b, "fr o"))

# =================== 29/12 · Estático Visa x Cielo (notícia) ===================
VI = '''<div class="pn rc"><div class="hd"><span>Visa · festas</span><span>x 2025</span></div>
<div class="ln"><span>e-commerce</span><b class="o">+21,2%</b></div><div class="ln"><span>loja física</span><b>+2,5%</b></div></div>'''
CI = '''<div class="pn rc"><div class="hd"><span>Cielo · dia 12.12</span><span>x 2025</span></div>
<div class="ln"><span>loja física</span><b class="o">+67,1%</b></div><div class="ln"><span>e-commerce</span><b>+24,1%</b></div></div>'''
b = f"""{org(450)}{chip("Varejo · fim de ano")}{logo()}
{big("Qual número", 150, 140)}{big("vale?", 300, 140, OR)}{av(860, 280, 160, 6)}
{ab(VI, 50, 520, -4)}{ab(CI, 560, 600, 4)}
{tag("nominal", "w", 140, 800, -3, 36)}{tag("sábado x sexta", "k", 620, 900, 3, 34)}
{blk("o recorte muda", 1040, 60, -1.5)}{blk("a <em>conclusão</em>", 1118, 76, 1)}
{pill("compare com a sua venda →", 1204, 66, -2, 36)}
{ft("Fontes: Mercado & Consumo, 22 e 23.12.26 (Visa e Cielo)")}"""
w("p_numeros", P5(b))

# =================== 30/12 · Vídeo: a planilha de verba do mês (método) ===================
VB = '''<div class="pn" style="width:900px"><div class="hd"><span>Verba de janeiro · ilustrativo</span><span>revisão mensal</span></div>
<table class="tb" style="font-size:24px"><tr><th>canal</th><th>verba</th><th>custo por venda</th><th>ação</th></tr>
<tr><td>Search</td><td>R$ 12 mil</td><td>R$ 85</td><td><span class="mt g">manter</span></td></tr>
<tr><td>Meta</td><td>R$ 8 mil</td><td>R$ 120</td><td><span class="mt a">novo criativo</span></td></tr>
<tr><td>PMax</td><td>R$ 5 mil</td><td>R$ 140</td><td><span class="mt">reduzir</span></td></tr>
<tr><td>reserva de teste</td><td>R$ 2 mil</td><td>sem meta</td><td><span class="mt a">testar</span></td></tr></table></div>'''
b = f"""{org(470)}{chip("Método · virada de mês")}{logo()}
{big("Verba se revisa", 150, 128)}{big("todo mês", 290, 128, OR)}{av(860, 300, 160, 6)}
{ab(VB, 60, 520, -2, .96)}
{tag("o plano do ano é ponto de partida", "k", 260, 920, 3, 32)}
{blk("a verba segue o", 1056, 60, -1.5, 52)}{blk("<em>custo por venda</em> real", 1126, 76, 1, 52)}
{pill("e guarda uma reserva de teste →", 1204, 66, -2, 34)}
{ft("Planilha ilustrativa", 28)}"""
w("p_verba", P5(b))

# =================== 31/12 · Estático Ignite: RAIO-X antes de escalar ===================
RX = '''<div class="pn chk" style="width:760px"><div class="hd"><span>RAIO-X de janeiro · ilustrativo</span><span>antes de escalar</span></div>
<div><i class="v"></i>a conversão da meta é a venda</div>
<div><i class="v"></i>termos de pesquisa sem vazamento</div>
<div><i></i>a página entrega o que o anúncio promete</div>
<div><i></i>verba dividida por canal e por custo</div>
<div><i></i>criativos com data para sair do ar</div></div>'''
b = f"""{org(470)}{chip("Ignit Agency · gestão de mídia")}{logo()}
{big("Raio-X antes", 150, 140)}{big("de escalar", 290, 140, OR)}{av(860, 430, 160, 6)}
{ab(RX, 60, 520, -2)}
{tag("Google Ads", "w", 760, 660, 4, 34)}{tag("Meta Ads", "k", 790, 750, -3, 34)}
{blk("verba nova em conta torta", 1040, 60, -1.5, 52)}{blk("<em>escala</em> o erro", 1118, 76, 1)}
{pill("comente RAIO-X que eu te chamo →", 1204, 66, -2, 34)}
{ft("Checklist ilustrativo")}"""
w("p_raiox", P5(b))

# =================== 01/01 · Carrossel Muse: conversa vira sinal de anúncio (notícia) ===================
NM = "Meta · Muse"; TM = 8
FM = "Fontes: post da Meta de 18.12.26, via PPC Land (20.12.26) · telas ilustrativas"
MU = '''<div class="pn ia" style="width:620px"><div class="hd"><span>Muse · ilustrativo</span><span>Interests ligado</span></div>
<div class="u">Quero um tênis de corrida até R$ 400 para começar em janeiro.</div>
<div class="a"><b>Muse</b>Para quem está começando, vale um modelo com bom amortecimento...</div>
<div class="a" style="background:#FFF1EA"><b style="color:#C2410C">resumo de interesses</b>corrida · tênis até R$ 400 · começa em janeiro</div></div>'''
b = f"""{org(470)}{chip(NM)}{logo()}
{big("A conversa", 150, 140)}{big("vira sinal", 290, 140, OR)}{av(870, 300, 150, 6)}
{ab(MU, 400, 470, 3, .92)}
{tag("Facebook e Instagram", "w", 50, 830, -3, 36)}{tag("não antes de 31/03", "k", 70, 920, 2, 38)}
{blk("a Meta vai usar o resumo", 1040, 60, -1.5, 52)}{blk("das conversas no <em>Muse</em>", 1118, 76, 1)}
{pill("arrasta para ver o que vai →", 1204, 66, -2, 36)}{dots(1, TM)}"""
w("cms_01", P5(b))

TLM = '''<div class="pn" style="width:720px;padding:26px 30px"><div class="tl"><div>03.12<small>Muse em português no Brasil</small></div>
<div class="o">18.12<small>Meta lança o Interests no Muse</small></div><div class="q">31.03<small>primeira data possível para anúncios</small></div></div></div>'''
b = f"""{chip(NM)}{logo()}
{big("O que<br>mudou", 150, 160)}{sub("Um conector leva interesses do Muse para os outros apps.", 470, 38, "right:120px")}
{ab(TLM, 60, 600, -2)}
{tag("lançamento nos próximos dias", "k", 520, 560, 4, 30)}
{blk("antes de abril,", 1040, 60, -1.5)}{blk("<em>nada</em> muda no anúncio", 1118, 76, 1)}
{pill("e o que vai junto →", 1204, 66, -2, 36)}{dots(2, TM)}{nxt()}"""
w("cms_02", P5(b))

VAI = '''<div class="pn ex" style="width:800px"><div class="hd"><span>O que o conector compartilha</span></div>
<div><em class="s">vai</em>um resumo de interesses e preferências de compra</div>
<div><em class="n">não vai</em>a conversa inteira</div>
<div><em class="x">fica de fora</em>informação muito pessoal, sem lista publicada</div></div>'''
b = f"""{org(470)}{chip(NM)}{logo()}
{big("Vai o<br>resumo", 150, 160)}
{ab(VAI, 60, 560, 1.5)}
{tag("palavras da própria Meta", "w", 560, 880, -3, 30)}
{blk("o anúncio ganha", 1040, 60, -1.5)}{blk("<em>intenção</em> declarada", 1118, 76, 1)}
{pill("e quem já entra ligado →", 1204, 66, -2, 36)}{dots(3, TM)}{nxt()}"""
w("cms_03", P5(b))

LIG = '''<div class="pn ex" style="width:820px"><div class="hd"><span>Interests · padrão</span></div>
<div><em class="x">ligado</em>usuário novo do Muse que já tem perfil na Conta Meta</div>
<div><em class="n">escolha</em>quem já usa pode ligar ou desligar quando quiser</div>
<div><em class="s">controle</em>ver o resumo, editar, remover e desconectar</div></div>'''
b = f"""{chip(NM)}{logo()}
{big("Já entra<br>ligado", 150, 160)}{sub("Para quem chega agora.", 470, 42)}
{ab(LIG, 60, 600, -2)}
{tag("opt-out, não opt-in", "o", 620, 520, 4, 36)}
{blk("o padrão decide", 1040, 60, -1.5)}{blk("o <em>tamanho</em> do sinal", 1118, 76, 1)}
{pill("e o Brasil? →", 1204, 66, -2, 36)}{dots(4, TM)}{nxt()}"""
w("cms_04", P5(b))

BR = '''<div class="pn ex" style="width:780px"><div class="hd"><span>Brasil · o que se sabe</span></div>
<div><em class="s">sim</em>o Muse fala português aqui desde 03/12</div>
<div><em class="n">aberto</em>o post da Meta diz "most regions" e não cita países</div></div>'''
b = f"""{org(470)}{chip(NM)}{logo()}
{big("E o<br>Brasil?", 150, 170)}
{ab(BR, 60, 600, 1.5)}
{tag("vale confirmar na Central da Meta", "k", 320, 860, -3, 30)}
{blk("até abril, acompanhe", 1040, 60, -1.5)}{blk("e <em>prepare</em> a casa", 1118, 76, 1)}
{pill("o que eu faria →", 1204, 66, -2, 36)}{dots(5, TM)}{nxt()}"""
w("cms_05", P5(b))

PG = '''<div class="pn ex" style="width:820px"><div class="hd"><span>Página do produto · checklist</span></div>
<div><span class="nb o">✓</span>preço e parcelas visíveis</div>
<div><span class="nb o">✓</span>prazo de entrega por CEP</div>
<div><span class="nb">?</span>troca e devolução na própria página</div></div>'''
b = f"""{chip(NM)}{logo()}
{tag("passo 1", "o", 62, 150, -3, 40)}
{big("Responda a dúvida", 240, 128)}{sub("O que a pessoa pergunta à IA precisa estar na página.", 530, 38, "right:120px")}
{ab(PG, 60, 610, -1.5)}
{blk("intenção sem resposta", 1040, 60, -1.5)}{blk("vira clique <em>perdido</em>", 1118, 76, 1)}
{dots(6, TM)}{nxt()}"""
w("cms_06", P5(b))

P23 = '''<div class="pn ex" style="width:820px"><div class="hd"><span>Passos 2 e 3</span></div>
<div><span class="nb o">2</span>catálogo com título, foto e preço iguais aos da página</div>
<div><span class="nb o">3</span>a partir de abril, teste com grupo de comparação</div></div>'''
b = f"""{org(470)}{chip(NM)}{logo()}
{tag("passos 2 e 3", "o", 62, 150, -3, 40)}
{big("Catálogo e teste", 240, 128)}
{ab(P23, 60, 520, 1.5)}
{tag("data no painel: 31/03", "k", 520, 840, -3, 34)}
{blk("sinal novo pede", 1040, 60, -1.5)}{blk("<em>leitura</em> separada", 1118, 76, 1)}
{dots(7, TM)}{nxt()}"""
w("cms_07", P5(b))

b = f"""{chip(NM)}{logo()}{av(60, 150, 200, -5)}
{blk("você deixaria a IA", 400, 60, -1.5, 66)}{blk("contar seus interesses", 490, 76, 1, 66)}{blk(" para os anúncios?", 580, 60, -1, 66)}
{card('<div class="n">A</div><div><b>deixaria</b></div>', 60, 730, -3, 400)}
{card('<div class="n">B</div><div><b>desligaria</b></div>', 520, 760, 3, 400)}
{pill("me conta nos comentários →", 940, 66, -2, 44)}
{ft(FM, 90)}{dots(8, TM)}"""
w("cms_08", P5(b, "fr o"))

# =================== Capa do artigo (1920x1080) ===================
ORC = '''<div class="pn" style="width:720px"><div class="hd"><span>Orçamento de trás para frente · ilustrativo</span></div>
<table class="tb" style="font-size:26px"><tr><td>meta de vendas no ano</td><td>2.400</td></tr>
<tr><td>custo por venda aceitável</td><td>R$ 90</td></tr>
<tr><td>mídia necessária</td><td><b style="color:#D9480F">R$ 216 mil</b></td></tr>
<tr><td>reserva de teste</td><td>10%</td></tr></table></div>'''
b = f"""<div class="org" style="left:1180px;top:0;height:auto"></div>{chip("Artigo · método")}
<div class="logo" style="right:60px"><span>{RAIO.format(c=OR)}</span>IGNIT AGENCY</div>
{big("O orçamento<br>de mídia<br>do ano", 170, 120)}{tag("de trás para frente", "o", 62, 575, -3, 44)}
{sub("Começa na meta de vendas, não na porcentagem do faturamento.", 700, 38, "width:1000px")}{av(920, 790, 190, 6)}
{blk("a conta <em>começa</em> na venda", 860, 60, -1.5, 46)}
{ab(ORC, 1150, 330, 2.5, 1.04)}"""
w("art_capa", P5(b, "fr wide"))
