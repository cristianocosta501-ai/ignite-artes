"""Página da Ignite no LinkedIn · posts de 04 a 15/01/2027.
Linguagem 'criador', SEMPRE só o logo da Ignite (sem avatar, sem nome do Cristiano).
Uso: python3 semana.py  (gera html/ ao lado; render em build.sh)"""
from base_ig import *

# =================== 04/01 · Conta parada no recesso ===================
RC = '''<div class="pn chk" style="width:780px"><div class="hd"><span>Antes de religar · ilustrativo</span><span>primeira semana</span></div>
<div><i class="v"></i>pagamento e limite da conta em dia</div>
<div><i class="v"></i>anúncio de Natal e de recesso fora do ar</div>
<div><i></i>WhatsApp sem a mensagem de ausência</div>
<div><i></i>horário do Google de volta ao normal</div>
<div><i></i>verba voltando aos poucos</div></div>'''
b = f"""{org(470)}{chip("Gestão de tráfego · janeiro")}{logo()}
{big("Antes de", 150, 150)}{big("religar a verba", 290, 128, OR)}
{ab(RC, 60, 500, -2)}
{tag("conta parou em 23/12", "k", 610, 440, 4, 30)}{tag("volta em 05/01", "w", 700, 955, -3, 34)}
{blk("o anúncio voltou, mas", 1040, 60, -1.5, 52)}{blk("o <em>atendimento</em> voltou?", 1118, 76, 1, 52)}
{pill("leva uma manhã, não uma semana", 1204, 66, -2, 34)}
{ft("Checklist e datas ilustrativos")}"""
w("p_recesso", P5(b))

# =================== 06/01 · Notícia: formulário de lead no Google Ads ===================
LF = '''<div class="adw" style="width:600px"><div class="lb">Anúncio de pesquisa · ilustrativo</div>
<div class="pr"><i></i><div><b>Clínica Exemplo</b><span>Agende a sua avaliação</span></div></div>
<div class="gt"><small>formulário do Google</small>nome · telefone · melhor horário</div>
<div class="gt" style="background:#141518;color:#fff;border-color:#D9480F"><small style="color:#FF9A6B">enviar</small>o contato fica na conta, sem abrir o site</div></div>'''
b = f"""{org(470)}{chip("Google Ads · novidade")}{logo()}
{big("Formulário", 150, 150)}{big("agora tem piso", 290, 122, OR)}
{ab(LF, 420, 470, 3, .95)}
{tag("US$ 1.000 na conta", "w", 50, 540, -3, 40)}{tag("anúncio responsivo", "k", 70, 640, 2, 36)}{tag("lance por conversão", "o", 50, 735, -2, 34)}
{blk("conta pequena pode", 1040, 60, -1.5, 52)}{blk("<em>ficar sem</em> o formato", 1118, 76, 1, 52)}
{pill("confira antes de montar a campanha", 1204, 66, -2, 34)}
{ft("Fonte: Search Engine Roundtable, 29.12.26 · anúncio ilustrativo")}"""
w("p_formulario", P5(b))

# =================== 08/01 · Contato sem resposta no WhatsApp ===================
WA = '''<div class="wa"><div class="hd2"><i></i>Loja Exemplo</div>
<div class="tag2">veio do anúncio</div>
<div class="m r">Oi! Vi o anúncio. Ainda tem a mesa de 6 lugares?<small>09:12</small></div>
<div class="m r">Qual o prazo de entrega?<small>09:14</small></div>
<div class="m r">Consegue me passar o valor?<small>11:40</small></div>
<div class="tag2" style="background:#141518;color:#fff">sem resposta</div>
<div class="m s">Oi! Tem sim, posso te ajudar?<small>16:05</small></div>
<div class="m r">Já fechei em outra loja, obrigado<small>16:20</small></div></div>'''
b = f"""{org(470)}{chip("Vender pelo WhatsApp")}{logo()}
{big("Ninguém", 150, 160)}{big("respondeu", 300, 160, OR)}
{phone_(WA, 640, 430, 5, 1.22, "16:20")}
{tag("o anúncio trouxe", "w", 60, 470, -3, 40)}{tag("7 horas depois", "k", 80, 570, 2, 40)}{tag("venda perdida", "o", 60, 670, -2, 38)}
{card('<div><b>o que a gente mede</b><small>tempo até a primeira resposta</small></div><u></u>', 60, 800, -1.5, 520)}
{blk("tempo de resposta", 1040, 60, -1.5, 52)}{blk("é número de <em>mídia</em>", 1118, 76, 1, 52)}
{pill("o clique já foi pago", 1204, 66, -2, 34)}
{ft("Conversa, loja e horários ilustrativos")}"""
w("p_whatsapp", P5(b))

# =================== 11/01 · Carrossel: o primeiro mês de uma conta ===================
NS = "Ignit Agency · bastidor"; TS = 6
SEM = '''<div class="pn" style="width:820px;padding:26px 30px"><div class="hd"><span>Primeiro mês · roteiro</span><span>4 semanas</span></div><div class="tl">
<div class="o">semana 1<small>RAIO-X e medição da venda</small></div><div>semana 2<small>fechar o que vaza verba</small></div>
<div>semana 3<small>criativo e página</small></div><div class="q">semana 4<small>primeiro relatório com decisão</small></div></div></div>'''
b = f"""{org(470)}{chip(NS)}{logo()}
{big("O primeiro mês", 150, 128)}{big("de uma conta", 280, 128, OR)}
{ab(SEM, 60, 450, -2, .95)}
{tag("agência de marketing", "w", 640, 930, 4, 34)}
{blk("antes de mexer em campanha,", 1040, 60, -1.5, 50)}{blk("a gente <em>mede</em>", 1118, 76, 1, 52)}
{pill("arrasta para ver semana a semana →", 1204, 66, -2, 34)}{dots(1, TS)}"""
w("pm_01", P5(b))

def semana(n, tit, sb, cena, t1, t2, bl1, bl2, pil, foot_):
    return f"""{chip(NS)}{logo()}
<div class="num">{n}</div>
<div class="st" style="top:410px">{tit}</div>
{sub(sb, 610, 38, "right:120px")}
{cena}
{tag(t1[0], t1[1], t1[2], t1[3], t1[4], 32)}{tag(t2[0], t2[1], t2[2], t2[3], t2[4], 32)}
{blk(bl1, 1060, 60, -1.5, 48)}{blk(bl2, 1130, 76, 1, 48)}
{ft(foot_, 90)}{dots(n + 1, TS)}{nxt()}"""

C1 = '''<div class="pn ex" style="width:780px"><div class="hd"><span>Semana 1 · o que a gente confere</span></div>
<div><em class="s">ok</em>a conversão da meta é a venda, ou o passo mais perto dela</div>
<div><em class="x">falta</em>a venda do WhatsApp volta para a plataforma</div>
<div><em class="n">anotar</em>de onde veio cada contato</div></div>'''
b = semana(1, "A venda está<br>sendo medida?", "Sem isso, qualquer ajuste é chute.", ab(C1, 60, 690, -1.5),
           ("RAIO-X", "o", 700, 200, 5), ("relatório em 7 dias", "k", 620, 300, -3),
           "medir vem antes", "de <em>otimizar</em>", "", "Exemplo ilustrativo")
w("pm_02", P5(b))

C2 = '''<div class="pn" style="width:800px"><div class="hd"><span>Termos de pesquisa · ilustrativo</span><span>gasto sem venda</span></div>
<table class="tb" style="font-size:24px"><tr><th>termo</th><th>gasto</th><th>vendas</th></tr>
<tr><td>mesa de jantar grátis</td><td>R$ 310</td><td><span class="mt a">0</span></td></tr>
<tr><td>como fazer mesa</td><td>R$ 240</td><td><span class="mt a">0</span></td></tr>
<tr><td>mesa 6 lugares preço</td><td>R$ 420</td><td><span class="mt g">5</span></td></tr></table></div>'''
b = semana(2, "Fechar o que<br>vaza verba", "Termo, público e horário que gastam sem vender.", ab(C2, 60, 690, -1.5),
           ("negativar", "k", 700, 200, 5), ("cortar antes de somar", "w", 560, 300, -3),
           "a verba que sobra", "vai para o que <em>vende</em>", "", "Termos e valores: exemplo ilustrativo")
w("pm_03", P5(b))

C3 = '''<div class="pn ex" style="width:800px"><div class="hd"><span>Semana 3 · teste</span></div>
<div><em class="n">antes</em>um criativo rodando desde outubro</div>
<div><em class="s">teste</em>3 ganchos novos, mesma oferta</div>
<div><em class="x">página</em>preço e contato no primeiro rolar</div></div>'''
b = semana(3, "Criativo<br>e página", "O anúncio promete, a página precisa cumprir.", ab(C3, 60, 690, -1.5),
           ("um teste por vez", "o", 640, 200, 5), ("prazo para medir", "k", 640, 300, -3),
           "cada teste tem", "<em>data</em> para acabar", "", "Exemplo ilustrativo")
w("pm_04", P5(b))

C4 = '''<div class="pn db" style="width:800px"><div class="hd"><span>Relatório de segunda · dados fictícios</span><span>semana 4</span></div>
<div class="kp"><div><small>contatos</small><b>86</b></div><div><small>orçamentos</small><b>31</b></div><div class="on"><small>vendas</small><b>9</b></div></div>
<div class="row"><div class="bx"><small>decisão da semana</small><div class="nt"><b>1</b>subir a verba do termo que vende</div><div class="nt"><b>2</b>responder em até 15 minutos</div></div></div></div>'''
b = semana(4, "O relatório<br>que decide", "Toda segunda, com a venda primeiro.", ab(C4, 60, 680, -1.5),
           ("painel", "w", 760, 200, 5), ("uma decisão por escrito", "k", 520, 300, -3),
           "o relatório termina", "numa <em>decisão</em>", "", "Dados fictícios")
w("pm_05", P5(b))

b = f"""<div class="org" style="height:1350px"></div>{chip(NS)}{logo()}
{big("Comece pelo", 200, 136, INK)}{big("RAIO-X", 340, 220, "#fff")}
{sub("Diagnóstico gratuito da sua conta de Google Ads e Meta Ads, em relatório, entregue em até 7 dias.", 600, 46, "right:110px;color:#141518")}
{tag("gratuito", "k", 70, 860, -3, 44)}{tag("em até 7 dias", "w", 330, 870, 2, 44)}
{blk("comente <em>RAIO-X</em>", 1040, 60, -1.5, 60)}
{pill("a gente chama você", 1150, 66, -2, 38)}{dots(6, TS)}"""
w("pm_06", P5(b, "fr o"))

# =================== 13/01 · Como a empresa aparece na resposta da IA ===================
AI = '''<div class="sc"><div class="sbar"><i></i>mesa de jantar 6 lugares perto de mim</div>
<div class="aio"><div class="t">Visão geral criada por IA · ilustrativo</div>
<p>Três lojas do bairro têm o modelo de 6 lugares, com entrega na semana e preço no site.</p>
<div class="ln"><i></i>Loja Exemplo · preço e prazo na página</div><div class="ln"><i></i>Móveis Modelo · perfil com horário</div></div>
<div class="res"><span>lojaexemplo.com.br</span><b>Mesa 6 lugares a partir de R$ 1.890</b><p>Entrega em 5 dias úteis. Retire na loja.</p></div></div>'''
CK = '''<div class="pn ck" style="width:560px;padding:18px 24px"><div class="hd"><span>O que o Google pede</span></div>
<div><span class="y">✓</span>página indexada<em></em></div><div><span class="y">✓</span>informação atualizada<em></em></div>
<div><span>✓</span>perfil da empresa<em></em></div><div><span>✓</span>foto e vídeo próprios<em></em></div></div>'''
b = f"""{org(470)}{chip("Marketing para pequenas empresas")}{logo()}
{big("A resposta da IA", 150, 118)}{big("lê o seu site", 280, 128, OR)}
{phone_(AI, 690, 430, 5, 1.16)}
{ab(CK, 50, 470, -2, .98)}
{tag("sem marcação especial", "k", 70, 850, 2, 34)}
{blk("o básico bem feito", 1040, 60, -1.5, 52)}{blk("é o que <em>aparece</em>", 1118, 76, 1, 52)}
{pill("e o Search Console já mostra", 1204, 66, -2, 34)}
{ft("Fonte: Google Search Central, atualizado em 02.12.26 · tela ilustrativa")}"""
w("p_ia", P5(b))

# =================== 15/01 · Gasta e não vende ===================
OR_ = '''<div class="pn" style="width:640px;padding:24px 28px"><div class="hd"><span>Onde a gente olha · nesta ordem</span></div>
<div class="ex">
<div><span class="nb o">1</span>a conversão que a campanha persegue</div>
<div><span class="nb">2</span>os termos e públicos que levam a verba</div>
<div><span class="nb">3</span>a página depois do clique</div>
<div><span class="nb">4</span>quanto tempo o atendimento leva</div>
<div><span class="nb">5</span>só então, o criativo</div></div></div>'''
b = f"""{org(470)}{chip("Meta Ads · Google Ads")}{logo()}
{big("Gasta e", 150, 160)}{big("não vende?", 300, 160, OR)}
{ab(OR_, 60, 500, -2)}
{tag("trocar criativo", "w", 720, 560, 4, 36)}{tag("trocar agência", "k", 740, 660, -3, 36)}
{tag("<s>primeiro</s> por último", "o", 700, 770, 2, 32)}
{blk("o criativo leva a culpa,", 1040, 60, -1.5, 52)}{blk("a <em>conversão</em> errada fica", 1118, 76, 1, 50)}
{pill("comece pelo item 1", 1204, 66, -2, 34)}
{ft("Ordem de análise da Ignite")}"""
w("p_gasta", P5(b))
