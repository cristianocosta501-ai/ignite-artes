"""Peças da semana 21 a 25/12/2026 · LinkedIn pessoal do Cristiano (linguagem 'criador').
Sem cases desde 14/12/2026: tendências e novidades do marketing.
Uso: python3 semana.py  (gera html/ ao lado; render feito por build.sh)"""
from kit import *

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

# =================== 21/12 · Carrossel anúncios na resposta de IA (notícia) ===================
NI = "Google · busca com IA"; TI = 8
FI = "Fonte: Tecnoblog, 16.12.26, e post de Dan Taylor (Google) no X · telas e marcas ilustrativas"
BUSCA = """<div class="sc"><div class="sbar"><i></i>presente para quem faz trilha até R$ 200</div>
<div class="aio2"><div class="t">Resumo de IA</div><p>Para quem faz trilha, garrafas térmicas, lanternas de cabeça e meias técnicas costumam agradar...</p>
<div class="spn"><i class="o"></i><div><b>Garrafa térmica 750 ml</b><em>R$ 129</em> · Aura Garrafas</div><u>Patrocinado</u></div>
<div class="gen">combina com o pedido de presente até R$ 200</div>
<div class="spn"><i></i><div><b>Lanterna de cabeça</b><em>R$ 89</em> · Loja Exemplo</div><u>Patrocinado</u></div></div>
<div class="res"><span>blogdotrekking.com.br</span><b>12 presentes para quem faz trilha</b><p>Selecionamos itens de até R$ 200...</p></div></div>"""

b = f"""{org(470)}{chip(NI)}{logo()}
{big("Anúncio na<br>resposta", 150, 128)}{big("da IA", 410, 110, OR)}{av(850, 330, 170, 6)}
{sub("chegou à busca do Google no Brasil.", 545, 36, "right:330px")}
{phone_(BUSCA, 712, 540, 6, 1.12)}
{tag("Resumos de IA", "w", 62, 660, -3, 38)}{tag("Modo IA", "k", 120, 745, 2, 38)}
{card('<div><b>texto e Shopping</b><small>marcados como Patrocinado</small></div>', 60, 850, -3, 440)}
{blk("o anúncio entra", 1040, 60, -1.5)}{blk("<em>dentro</em> da resposta", 1118, 76, 1)}
{pill("arrasta para ver o que muda →", 1204, 66, -2, 36)}{dots(1, TI)}"""
w("cia_01", P4(b))

FL = '''<div class="tl"><div class="o">26.11<small>começa para uma parcela pequena de usuários</small></div>
<div class="o">16.12<small>Google oficializa para Brasil e México</small></div>
<div class="q">2027<small>relatório e controles: ainda sem detalhe</small></div></div>'''
b = f"""{chip(NI)}{logo()}
{big("O que<br>mudou", 150, 160)}{sub("Anúncio oficial em 16 de dezembro.", 445, 42)}
{ab('<div class="pn" style="width:620px;padding:26px 30px">' + FL + '</div>', 60, 560, -2)}
{tag("Brasil", "o", 720, 600, -4, 44)}{tag("México", "k", 760, 700, 3, 44)}
{blk("vale para quem busca", 1040, 60, -1.5)}{blk("<em>no Brasil</em> a partir de agora", 1118, 76, 1, 52)}
{pill("e o anúncio pode ganhar um texto →", 1204, 66, -2, 34)}{dots(2, TI)}{nxt()}"""
w("cia_02", P4(b))

AD = '''<div class="adw" style="width:760px"><div class="lb">Patrocinado · ilustrativo</div>
<div class="pr"><i></i><div><b>Garrafa térmica 750 ml</b><span>R$ 129 · Aura Garrafas · entrega amanhã</span></div></div>
<div class="gt"><small>texto gerado pelo Gemini</small>Combina com quem pediu presente de trilha até R$ 200.</div></div>'''
b = f"""{org(470)}{chip(NI)}{logo()}
{big("Um texto<br>que você", 150, 150)}{big("não escreve", 430, 110, OR)}
{ab(AD, 60, 610, -2)}
{tag("o anunciante não edita", "k", 560, 900, 3, 36)}
{blk("o Gemini pode ligar", 1040, 60, -1.5)}{blk("o anúncio à <em>pergunta</em>", 1118, 76, 1)}
{pill("em alguns casos, segundo o Google →", 1204, 66, -2, 34)}{dots(3, TI)}{nxt()}"""
w("cia_03", P4(b))

DUV = '''<div class="pn ck" style="width:760px;padding:14px 28px"><div class="hd" style="margin:8px 0 0"><span>Ainda sem resposta na notícia</span></div>
<div><span>?</span>Quais campanhas entram</div><div><span>?</span>Relatório separado desse espaço</div><div><span>?</span>Como excluir, se quiser</div></div>'''
b = f"""{chip(NI)}{logo()}
{big("O que<br>falta saber", 150, 150)}{sub("A notícia não detalha a parte de quem compra.", 430, 40, "right:100px")}
{ab(DUV, 60, 560, -2)}
{tag("acompanhe a Central de Ajuda", "o", 300, 880, 3, 34)}
{blk("até lá, olhe o que", 1040, 60, -1.5)}{blk("<em>você controla</em>", 1118, 76, 1)}
{pill("o que eu faria agora →", 1204, 66, -2, 36)}{dots(4, TI)}{nxt()}"""
w("cia_04", P4(b))

FEED = '''<div class="pn" style="width:900px"><div class="hd"><span>Merchant Center · ilustrativo</span><span>o que a resposta mostra</span></div>
<table class="tb"><tr><th>campo</th><th>status</th></tr>
<tr><td>Título com tipo, tamanho e uso</td><td><span class="mt a">ok</span></td></tr>
<tr><td>Foto do produto em fundo limpo</td><td><span class="mt a">ok</span></td></tr>
<tr><td>Preço igual ao da página</td><td><span class="mt g">divergente</span></td></tr>
<tr><td>Estoque e prazo de entrega</td><td><span class="mt g">faltando</span></td></tr></table></div>'''
b = f"""{org(470)}{chip(NI)}{logo()}
{tag("passo 1", "o", 62, 150, -3, 40)}
{big("Feed<br>completo", 240, 160)}{sub("Foto, preço e loja vão para a resposta.", 520, 40)}
{ab(FEED, 60, 620, 1.5)}
{blk("o feed é a vitrine", 1040, 60, -1.5)}{blk("<em>dentro</em> da resposta", 1118, 76, 1)}
{dots(5, TI)}{nxt()}"""
w("cia_05", P4(b))

TERM = '''<div class="pn" style="width:900px"><div class="hd"><span>Termos de pesquisa · ilustrativo</span><span>semana</span></div>
<table class="tb"><tr><th>termo</th><th>tipo</th></tr>
<tr><td>garrafa térmica 750 ml</td><td><span class="mt">produto</span></td></tr>
<tr><td>presente para quem faz trilha até 200</td><td><span class="mt a">pergunta longa</span></td></tr>
<tr><td>qual garrafa mantém gelado mais tempo</td><td><span class="mt a">pergunta longa</span></td></tr></table></div>'''
b = f"""{chip(NI)}{logo()}
{tag("passo 2", "o", 62, 150, -3, 40)}
{big("Leia os<br>termos", 240, 160)}{sub("Toda semana, de olho nas perguntas longas.", 520, 40)}
{ab(TERM, 60, 620, -1.5)}
{blk("a pergunta mostra", 1040, 60, -1.5)}{blk("<em>onde</em> o anúncio caiu", 1118, 76, 1)}
{dots(6, TI)}{nxt()}"""
w("cia_06", P4(b))

NT = '''<div class="pn db" style="width:620px"><div class="hd"><span>Painel · o que mudou</span></div>
<div class="nt"><b>01.12</b>cliques de IA no Search Console</div><div class="nt"><b>16.12</b>anúncios na resposta de IA</div><div class="nt"><b>01.01</b>ajuste de 2,9% no Google Ads</div></div>'''
b = f"""{org(470)}{chip(NI)}{logo()}
{tag("passo 3", "o", 62, 150, -3, 40)}
{big("Anote<br>a data", 240, 160)}{sub("e compare CTR e custo por venda antes e depois.", 520, 38, "right:120px")}
{ab(NT, 60, 620, -2, 1.25)}
{blk("sem a data, mudança", 1040, 60, -1.5)}{blk("de espaço vira <em>mistério</em>", 1118, 76, 1)}
{dots(7, TI)}{nxt()}"""
w("cia_07", P4(b))

b = f"""{chip(NI)}{logo()}{av(60, 150, 200, -5)}
{blk("você já viu um", 400, 60, -1.5, 66)}{blk("anúncio dentro da", 490, 76, 1, 66)}{blk("<em>resposta</em> de IA?", 580, 60, -1, 66)}
{card('<div class="n">A</div><div><b>já vi</b></div>', 60, 730, -3, 400)}
{card('<div class="n">B</div><div><b>ainda não</b></div>', 520, 760, 3, 400)}
{pill("me conta nos comentários →", 940, 66, -2, 44)}
{ft(FI, 90)}{dots(8, TI)}"""
w("cia_08", P4(b, "fr o"))

# =================== 22/12 · Estático Mercado Ads (tendência) ===================
MK = """<div class="mk"><div class="top"><span>buscar produtos, marcas e mais</span></div>
<div class="ban"><b>Os brindes do verão chegaram</b><em>até<br>40%</em><small>Patrocinado · Marca Exemplo</small></div>
<div class="gr"><div><i></i><b>Produto A</b><span>frete grátis</span><u>Patrocinado</u></div><div><i></i><b>Produto B</b><span>chega amanhã</span><u>Patrocinado</u></div>
<div><i></i><b>Produto C</b><span>frete grátis</span></div><div><i></i><b>Produto D</b><span>chega amanhã</span></div></div></div>"""
b = f"""{org(450)}{chip("Mídia de varejo · tendência")}{logo()}
{big("O varejo<br>faz a<br>campanha", 150, 132)}{av(850, 180, 160, 6)}
{phone_(MK, 712, 560, 5, 1.12)}
{tag("criação", "o", 62, 590, -3, 40)}{tag("plano de mídia", "k", 110, 676, 2, 38)}{tag("TV e exterior", "w", 70, 762, -2, 38)}
{card('<div class="n">136 mi</div><div><b>compradores</b><small>dado do varejista</small></div>', 60, 860, -3, 440)}
{blk("quem vende a mídia", 1040, 60, -1.5)}{blk("também <em>mede</em> a venda", 1118, 76, 1)}
{pill("pergunte isso no briefing →", 1204, 66, -2, 36)}
{ft("Fonte: Propmark, 15.12.26 · tela e marca ilustrativas")}"""
w("p_varejo", P4(b))

# =================== 23/12 · Vídeo: 3 perguntas antes de janeiro (método) ===================
PQ = '''<div class="pn ck" style="width:600px;padding:14px 26px"><div class="hd" style="margin:8px 0 0"><span>Retrospectiva da conta</span></div>
<div><span class="y">1</span>O que mudou o custo por venda?</div><div><span class="y">2</span>Que teste deixou resposta?</div><div><span class="y">3</span>Que verba não voltou?</div></div>'''
ANO = '''<div class="pn db" style="width:420px"><div class="hd"><span>2026 · mudanças de régua</span></div>
<div class="nt"><b>11.26</b>métrica de vídeo</div><div class="nt"><b>12.01</b>IA no Search Console</div><div class="nt"><b>12.16</b>anúncio na IA</div><div class="nt"><b>01.01</b>Google Ads +2,9%</div></div>'''
b = f"""{org(470)}{chip("Método · fim de ano")}{logo()}
{big("3 perguntas", 150, 150)}{big("antes de<br>janeiro", 290, 130, OR)}{av(860, 300, 160, 6)}
{ab(PQ, 40, 600, -2.5, 1.0)}
{ab(ANO, 620, 560, 3.5, 1.0)}
{tag("olhar para trás", "k", 62, 980, -3, 34)}
{blk("a retrospectiva explica", 1056, 60, -1.5, 52)}{blk("o <em>custo por venda</em>", 1126, 76, 1, 52)}
{pill("e anota as datas →", 1204, 66, -2, 36)}
{ft("Painel ilustrativo", 28)}"""
w("p_retro", P4(b))

# =================== 24/12 · Estático Ignite: a página depois do clique ===================
ADC = '''<div class="adw" style="width:440px"><div class="lb">Anúncio · ilustrativo</div>
<div class="pr"><i></i><div><b>Garrafa 750 ml</b><span>R$ 129 · frete grátis</span></div></div></div>'''
LP = """<div class="lp"><div class="hero"><div class="ld">carregando...</div></div>
<div class="tx"><b>Garrafas térmicas</b><p>Conheça nossa linha completa de produtos...</p></div>
<div class="fm"><i>nome</i><i>e-mail</i><i>telefone</i><i>CPF</i><i>CEP</i></div><div class="bt">Enviar</div></div>"""
b = f"""{org(470)}{chip("Ignit Agency · performance e sites")}{logo()}
{big("O custo<br>se perde", 150, 150)}{big("depois do clique", 430, 92, OR)}{av(860, 170, 160, 6)}
{ab(ADC, 50, 600, -4)}
{phone_(LP, 712, 560, 6, 1.1)}
{tag("cadê o preço?", "k", 520, 620, 4, 34)}{tag("5 campos", "w", 80, 800, -3, 38)}{tag("6 s no celular", "o", 120, 890, 2, 38)}
{blk("mídia e página", 1040, 60, -1.5)}{blk("se olham <em>juntas</em>", 1118, 76, 1)}
{pill("comente RAIO-X que eu te chamo →", 1204, 66, -2, 34)}
{ft("Anúncio e página ilustrativos")}"""
w("p_pagina", P4(b))

# =================== 25/12 · Carrossel Cide-Digital (notícia) ===================
NC = "Brasil · Cide-Digital"; TC = 8
FC = "Fontes: Mobile Time e DPL News, 11.12.26 · fatura ilustrativa"
FAT2 = '''<div class="pn fat" style="width:560px"><div class="hd"><span>Plataforma grande · ilustrativo</span></div>
<div class="ln"><span>Receita de publicidade no Brasil</span><b>100</b></div>
<div class="ln hl"><span>Cide-Digital<br><small>5% da receita bruta</small></span><b>5</b></div>
<div class="ln"><span>Repasse ao anunciante<br><small>nenhuma plataforma disse</small></span><b>?</b></div></div>'''
b = f"""{org(470)}{chip(NC)}{logo()}
{big("5%", 150, 230, OR)}{big("sobre as<br>big techs", 340, 112)}{av(850, 170, 170, 6)}
{ab(FAT2, 470, 560, 4)}
{tag("aprovada no Congresso", "w", 62, 620, -3, 36)}{tag("foi à sanção", "k", 110, 706, 2, 38)}
{card('<div><b>publicidade, intermediação e dados</b><small>receita bruta mensal</small></div>', 40, 820, -3, 420)}
{blk("o custo é da plataforma,", 1040, 60, -1.5, 54)}{blk("o <em>repasse</em> é a dúvida", 1118, 76, 1)}
{pill("arrasta para ver quem paga →", 1204, 66, -2, 36)}{dots(1, TC)}"""
w("ccd_01", P4(b))

b = f"""{chip(NC)}{logo()}
{big("Quem<br>paga", 150, 170)}{sub("Só grupo grande, nos dois limites.", 470, 42)}
{card('<div class="n">€ 750 mi</div><div><b>de receita global</b><small>no ano anterior</small></div>', 60, 580, -3, 620)}
{card('<div class="n">R$ 100 mi</div><div><b>no Brasil, nesses serviços</b><small>e os dois ao mesmo tempo</small></div>', 120, 750, 2.5, 660)}
{tag("cerca de R$ 4,5 bi", "o", 700, 200, -4, 38)}
{blk("a conta pequena", 1040, 60, -1.5)}{blk("não paga, mas <em>compra</em> dela", 1118, 76, 1, 52)}
{pill("e o que entra na base →", 1204, 66, -2, 36)}{dots(2, TC)}{nxt()}"""
w("ccd_02", P4(b))

TR = '''<div class="fl"><div class="bx on">Publicidade<small>anúncio e impulsionado</small></div>
<div class="bx">Intermediação<small>marketplace e apps</small></div><div class="bx">Dados<small>de brasileiros</small></div></div>'''
b = f"""{org(470)}{chip(NC)}{logo()}
{big("O que<br>entra", 150, 170)}{sub("Três tipos de receita no Brasil.", 470, 42)}
{ab(TR, 30, 620, -1.5, .9)}
{tag("exibido para usuário no Brasil", "w", 62, 840, -3, 34)}
{blk("anúncio, comissão", 1040, 60, -1.5)}{blk("e <em>dado</em> na mesma conta", 1118, 76, 1)}
{pill("e o calendário →", 1204, 66, -2, 36)}{dots(3, TC)}{nxt()}"""
w("ccd_03", P4(b))

TLC = '''<div class="tl"><div>09.12<small>Câmara aprova · 361 a 122</small></div><div>10.12<small>Senado aprova com mudanças</small></div>
<div class="o">11.12<small>Câmara fecha o texto · vai à sanção</small></div><div class="q">abril 2027<small>vigência prevista, segundo a DPL News</small></div></div>'''
b = f"""{chip(NC)}{logo()}
{big("O<br>calendário", 150, 150)}{sub("Alíquota de 5% mantida pela Câmara.", 430, 42)}
{ab('<div class="pn" style="width:700px;padding:26px 30px">' + TLC + '</div>', 60, 540, -2)}
{tag("redução para quem emprega: rejeitada", "k", 200, 950, 2, 30)}
{blk("o plano de 2027 já", 1040, 60, -1.5)}{blk("pega o <em>segundo trimestre</em>", 1118, 76, 1, 52)}
{pill("e quem disse o quê →", 1204, 66, -2, 36)}{dots(4, TC)}{nxt()}"""
w("ccd_04", P4(b))

b = f"""{org(470)}{chip(NC)}{logo()}
{big("Quem<br>absorve?", 150, 160)}{sub("A cobrança é da plataforma.", 445, 42)}
{card('<div class="n">2%</div><div><b>o que o IAB Brasil pediu</b><small>sobre receita líquida</small></div>', 60, 560, -3, 600)}
{card('<div><b>e a contribuição destacada na nota e na fatura de mídia</b><small>pedido do IAB Brasil</small></div>', 120, 720, 2.5, 680)}
{tag("repasse: ninguém disse", "w", 620, 220, -4, 34)}
{blk("sem anúncio de repasse,", 1040, 60, -1.5, 54)}{blk("o número ainda é <em>cenário</em>", 1118, 76, 1, 52)}
{pill("o que eu faria agora →", 1204, 66, -2, 36)}{dots(5, TC)}{nxt()}"""
w("ccd_05", P4(b))

CEN = '''<div class="pn" style="width:900px"><div class="hd"><span>Plano 2027 · cenários · números redondos</span></div>
<table class="tb" style="font-size:28px"><tr><th>cenário</th><th>a partir de abril</th><th>custo por venda</th></tr>
<tr><td>sem repasse</td><td>mídia igual</td><td>R$ 100</td></tr>
<tr><td>repasse parcial</td><td>mídia +2,5%</td><td>R$ 102,50</td></tr>
<tr><td>repasse total</td><td>mídia +5%</td><td><span class="mt a">R$ 105</span></td></tr></table></div>'''
b = f"""{chip(NC)}{logo()}
{tag("passo 1", "o", 62, 150, -3, 40)}
{big("Monte<br>cenários", 240, 160)}{sub("Mídia mais cara a partir de abril, como hipótese.", 520, 38, "right:120px")}
{ab(CEN, 60, 640, -1.5)}
{blk("cenário não é", 1040, 60, -1.5)}{blk("<em>previsão</em>", 1118, 76, 1)}
{dots(6, TC)}{nxt()}"""
w("ccd_06", P4(b))

CK = '''<div class="pn ck" style="width:900px;padding:14px 28px"><div class="hd" style="margin:8px 0 0"><span>Passos 2 e 3</span></div>
<div><span class="y">2</span>Custo por venda mês a mês, por plataforma<em>mídia</em></div>
<div><span class="y">3</span>Taxa de marketplace no cálculo de margem<em>margem</em></div></div>'''
b = f"""{org(470)}{chip(NC)}{logo()}
{tag("passos 2 e 3", "o", 62, 150, -3, 40)}
{big("Separe<br>por canal", 240, 150)}
{ab(CK, 60, 560, -1.5)}
{tag("o repasse aparece primeiro no CPM", "k", 300, 880, 3, 32)}
{blk("quem mede por canal", 1040, 60, -1.5)}{blk("vê o repasse <em>cedo</em>", 1118, 76, 1)}
{dots(7, TC)}{nxt()}"""
w("ccd_07", P4(b))

b = f"""{chip(NC)}{logo()}{av(60, 150, 200, -5)}
{blk("você já colocou um", 400, 60, -1.5, 66)}{blk("cenário de repasse", 490, 76, 1, 66)}{blk("no plano de <em>2027</em>?", 580, 60, -1, 66)}
{card('<div class="n">A</div><div><b>já coloquei</b></div>', 60, 730, -3, 400)}
{card('<div class="n">B</div><div><b>vou esperar</b></div>', 520, 760, 3, 400)}
{pill("me conta nos comentários →", 940, 66, -2, 44)}
{ft(FC, 90)}{dots(8, TC)}"""
w("ccd_08", P4(b, "fr o"))

# =================== Capa do artigo (1920x1080) ===================
FUN = '''<div class="pn" style="width:700px"><div class="hd"><span>Qual etapa a conta otimiza · ilustrativo</span></div>
<table class="tb" style="font-size:26px"><tr><th>etapa</th><th>volume/mês</th><th>meta?</th></tr>
<tr><td>formulário enviado</td><td>420</td><td><span class="mt g">só leitura</span></td></tr>
<tr><td>lead qualificado</td><td>140</td><td><span class="mt a">meta</span></td></tr>
<tr><td>venda</td><td>18</td><td><span class="mt">volta do CRM</span></td></tr></table></div>'''
b = f"""<div class="org" style="left:1180px;top:0;height:auto"></div>{chip("Artigo · método")}
<div class="logo" style="right:60px"><span>{RAIO.format(c=OR)}</span>IGNIT AGENCY</div>
{big("A conversão<br>que a conta<br>otimiza", 170, 120)}{tag("a etapa mais funda com volume", "o", 62, 575, -3, 44)}
{sub("A plataforma busca mais gente parecida com quem converteu.", 700, 38, "width:1000px")}{av(920, 790, 190, 6)}
{blk("a meta <em>escolhe</em> o público", 860, 60, -1.5, 46)}
{ab(FUN, 1150, 330, 2.5, 1.04)}"""
w("art_capa", P4(b, "fr wide"))
print("ok")
