"""Textos da página da Ignite no LinkedIn, 04 a 15/01/2027. Gera ../agenda.json."""
import json, pathlib, re
INV = re.compile("[\u00ad\u180e\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff]")
P = []
def post(data, formato, tema, midia, texto, com="", doc=None):
    t = INV.sub("", texto.strip()); assert "\u2014" not in t and "\u2013" not in t, tema
    P.append(dict(data=data, hora="08:30", formato=formato, tema=tema, midia=midia, documentTitle=doc,
                  texto=t, primeiro_comentario=INV.sub("", com.strip()), caracteres=len(t)))

post("2027-01-04", "estatico", "Conta parada no recesso: o que conferir antes de voltar a verba", "p_recesso.png", """
A conta de anúncios volta do recesso antes da empresa.

É comum no começo de janeiro: a verba volta ao normal na segunda de manhã, e o resto da operação ainda está de férias. O anúncio de Natal continua no ar, a mensagem de ausência ainda responde no WhatsApp e o Google mostra o horário de feriado.

Antes de religar a verba, a gente confere cinco pontos:
→ pagamento e limite da conta em dia
→ anúncio de Natal e de recesso fora do ar
→ WhatsApp sem a mensagem de ausência, com alguém respondendo
→ horário do Perfil da Empresa no Google de volta ao normal
→ verba voltando aos poucos, e não de uma vez

O último ponto é o que mais pesa. A primeira semana do ano costuma ter procura diferente da de dezembro. Subir tudo no primeiro dia é pagar caro para descobrir isso.

Leva uma manhã. E evita pagar por contato que ninguém atende.

A sua conta já voltou ou ainda está no modo recesso?

#gestaodetrafego #trafegopago #pmes #marketingdigital
""")

post("2027-01-06", "estatico", "Notícia: formulário de lead do Google Ads como formato criativo passa a ter gasto mínimo", "p_formulario.png", """
O formulário de contato do Google Ads ficou mais exigente para conta pequena.

Segundo o Search Engine Roundtable (29/12), a Ajuda do Google Ads passou a listar requisitos para o formulário aparecer como formato criativo, aquele em que a pessoa deixa nome e telefone sem sair da busca:
→ gasto acima de US$ 1.000 na conta, ou de US$ 15.000 somando todas as contas
→ anunciante verificado
→ anúncio responsivo de pesquisa
→ lance focado em conversão
→ a meta "enviar formulário de lead" incluída na campanha

O texto não informa o período desse gasto nem a data de início. O formulário continua podendo aparecer como botão ou extensão. Segmentos sensíveis seguem de fora.

Na nossa leitura, isso pesa para quem está começando no Google Ads e queria captar contato direto no anúncio. Antes de montar a campanha de janeiro, vale conferir se a conta é elegível. Se não for, o caminho é uma página rápida com formulário curto.

Pelo mesmo texto, o formulário aceita até 18 perguntas, e o Google recomenda usar 7 ou menos.

Você usa formulário no Google Ads ou manda o clique para o site?

#googleads #anunciosnogoogle #trafegopago #pmes
""", com="""Fonte: Search Engine Roundtable, 29/12/2026, sobre a atualização da Ajuda do Google Ads: https://www.seroundtable.com/google-ads-lead-form-assets-doc-42802.html
Ajuda do Google Ads sobre formulários de lead: https://support.google.com/google-ads/answer/17079814""")

post("2027-01-08", "estatico", "O anúncio trouxe o contato e ninguém respondeu: tempo de resposta como número de mídia", "p_whatsapp.png", """
O anúncio fez a parte dele. A conversa morreu no WhatsApp.

A cena é comum: o contato chega às 9h, pergunta o preço, pergunta o prazo e recebe a primeira resposta no fim da tarde. Nessa hora, ele já fechou com quem respondeu antes.

No painel, esse contato aparece como sucesso. O custo por contato está ótimo. Só que a venda não veio, e a culpa costuma cair no anúncio.

Por isso, na Ignite, tempo de resposta entra no relatório junto com os números de mídia:
→ quanto tempo leva a primeira resposta, por dia da semana
→ quantos contatos ficaram sem resposta
→ em que horário os contatos chegam

Às vezes a melhor otimização da semana é uma mensagem pronta com preço e prazo, ou alguém cobrindo o horário de almoço. Antes de aumentar verba, vale saber se a equipe dá conta de responder o que já chega.

Quanto tempo a sua empresa leva para responder um contato que veio do anúncio?

#vendaspelowhatsapp #trafegopago #atendimento #pmes
""")

post("2027-01-11", "carrossel", "Bastidor: como a Ignite monta o primeiro mês de uma conta, semana a semana", "pm_primeiro-mes-de-uma-conta.pdf", """
O primeiro mês de uma conta na Ignite começa sem mexer em campanha.

Muita empresa contrata agência esperando ver tudo mudar na primeira semana. A gente prefere outra ordem, porque ajuste em cima de medição errada só acelera o erro.

Como o primeiro mês costuma ser:
→ Semana 1: RAIO-X. A venda está sendo medida? A conversão que a campanha persegue é a venda, ou o passo mais perto dela?
→ Semana 2: fechar o que vaza. Termo, público e horário que gastam sem vender saem antes de qualquer verba nova.
→ Semana 3: criativo e página. Um teste por vez, com prazo para medir, e a página cumprindo o que o anúncio promete.
→ Semana 4: o primeiro relatório de segunda, com a venda primeiro e uma decisão por escrito no fim.

No fim do mês, a conta pode até gastar o mesmo. A diferença é saber para onde vai cada real.

Quer começar pela primeira semana? Comente RAIO-X. É um diagnóstico gratuito da sua conta, em relatório, entregue em até 7 dias.

O que você esperaria ver no primeiro mês com uma agência de marketing?

#agenciademarketing #gestaodetrafego #googleads #metaads
""", doc="O primeiro mês de uma conta na Ignite")

post("2027-01-13", "estatico", "Como a empresa aparece na resposta da IA do Google: o que preparar no site e no perfil", "p_ia.png", """
Para aparecer na resposta de IA do Google, não existe truque.

O Google atualizou em 02/12 o guia sobre recursos de IA na busca, como as Visões gerais criadas por IA e o Modo IA. O recado principal: as boas práticas de SEO continuam valendo. Para ser usada, a página precisa estar indexada e poder aparecer na busca com trecho. E não é preciso nenhuma marcação especial no site.

O que o guia recomenda, na prática:
→ conteúdo útil, com ponto de vista próprio, e não cópia do que já existe
→ informação precisa e atualizada, como preço, prazo e horário
→ texto organizado em seções e títulos
→ fotos e vídeos de qualidade
→ para negócio local e loja, Perfil da Empresa no Google e Merchant Center em dia

E o Search Console já mostra quando as respostas de IA trazem um link para o seu site.

Na nossa leitura, isso é uma boa notícia para a pequena empresa. Quem mantém site e perfil completos e atualizados já está fazendo a maior parte do trabalho.

Quando foi a última vez que você revisou preço, horário e fotos no seu site e no seu perfil do Google?

#marketingparapequenasempresas #seo #google #pmes
""", com="""Fonte: Google Search Central, guia sobre recursos de IA na busca, atualizado em 02/12/2026: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide""")

post("2027-01-15", "estatico", "O anúncio gasta e não vende: onde olhar primeiro antes de trocar o criativo", "p_gasta.png", """
Quando o anúncio gasta e não vende, o criativo costuma ser o primeiro a cair. Para a gente, ele é o último a ser olhado.

Trocar o criativo é a mudança mais visível, e por isso a mais tentadora. Só que o problema costuma estar antes dele.

A ordem que a gente segue no Meta Ads e no Google Ads:
1. A conversão que a campanha persegue. Se a meta é clique ou contato barato, a plataforma entrega exatamente isso.
2. Os termos e públicos que levam a maior parte da verba.
3. A página depois do clique: preço, prazo e contato visíveis no celular.
4. O tempo que o atendimento leva para responder.
5. Só então, o criativo.

Trocar o criativo com a conversão errada é recomeçar o teste no mesmo lugar. E trocar de agência sem olhar esses pontos costuma levar o mesmo problema para outro contrato.

Na última vez que o seu anúncio parou de vender, o que foi trocado primeiro?

#metaads #googleads #trafegopago #pmes
""")

out = pathlib.Path(__file__).resolve().parent.parent / "agenda.json"
json.dump({"conta": "LinkedIn da Ignite (Metricool blogId 6822451)", "posts": P}, open(out, "w"), ensure_ascii=False, indent=1)
for p in P: print(p["data"], p["caracteres"], p["tema"][:60])
