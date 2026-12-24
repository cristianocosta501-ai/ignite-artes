"""Textos da semana 28/12/2026 a 01/01/2027 e geração do agenda.json."""
import json, re, pathlib
HERE = pathlib.Path(__file__).resolve().parent

P1 = """Quando o tráfego orgânico cai, a primeira pergunta deveria ser se a procura caiu junto.

Em 21 de dezembro, o Google anunciou que o Ask Advisor, o assistente de IA do Google Analytics, passou a usar dados do Google Trends. Na prática, dá para perguntar no chat se a busca pela sua categoria caiu no mesmo período em que o tráfego caiu. Segundo a PPC Land, por enquanto o recurso está em beta e só para propriedades em inglês. Outros idiomas não têm data.

O próprio Google avisa que o assistente pode errar. E o Trends mostra um índice de 0 a 100, a partir de uma amostra, e não volume de busca. Termo com pouca procura aparece como zero.

Mesmo sem o recurso em português, eu acho que vale adotar a pergunta agora, fazendo a conta à mão:

1. Separe a procura pela marca da procura pela categoria
2. Compare o mesmo mês com o ano anterior, não com o mês passado
3. Abra o Trends ao lado do GA4 antes de mexer em campanha ou site

Se a procura ficou estável e o tráfego caiu, o problema está no site ou na mídia. Se a procura caiu junto, a conversa é outra.

Quando o tráfego cai, você olha a procura antes de mexer?

#googleanalytics #ga4 #seo #performance"""
C1 = """Fontes: blog do Google, 21/12/2026: https://blog.google/products/marketingplatform/analytics/google-trends-ask-advisor/
PPC Land, 21/12/2026, sobre o anúncio e as limitações: https://ppc.land/is-it-just-us-google-analytics-now-checks-with-google-trends/"""

P2 = """Dois levantamentos do mesmo fim de ano parecem dizer coisas opostas sobre loja física e e-commerce.

Segundo a Visa, nas festas de fim de ano o gasto no e-commerce brasileiro cresceu 21,2% sobre 2025, contra 2,5% nas lojas físicas. A loja física ainda ficou com 81% do gasto. Segundo a Cielo, no dia 12.12 o faturamento das lojas físicas cresceu 67,1% e o do e-commerce, 24,1%, contra a mesma data de 2025. Os dois números são nominais e saíram no Mercado & Consumo, em 22 e 23 de dezembro.

Na minha leitura, os dois podem estar certos ao mesmo tempo. Um mede uma temporada, o outro mede um dia. E o próprio texto da Cielo lembra que o 12.12 caiu num sábado em 2026 e numa sexta em 2025.

Por isso, antes de levar um número de mercado para a reunião de janeiro, eu faria três perguntas:

1. Qual período ele mede, e se é igual ao da minha comparação
2. Se o dia da semana mudou de um ano para o outro
3. Se é valor nominal ou descontado da inflação

Depois disso, eu compararia com a venda da própria loja, no mesmo recorte.

Qual número de mercado você vai levar para o planejamento de janeiro?

#varejo #ecommerce #dados #marketing"""
C2 = """Fontes: Mercado & Consumo, 22/12/2026 (Visa Retail Spend Monitor): https://mercadoeconsumo.com.br/22/12/2026/ecommerce/e-commerce-cresce-212-no-brasil-e-registra-segunda-maior-alta-entre-paises-neste-fim-de-ano/
Mercado & Consumo, 23/12/2026 (Índice Cielo do Varejo Ampliado): https://mercadoeconsumo.com.br/23/12/2026/noticias-varejo/varejo-cresce-586-no-12-12-e-aquece-vendas-antes-do-natal/"""

P3 = """Na virada do mês, eu abro a mesma planilha antes de mexer em qualquer verba.

O plano anual de mídia é um ponto de partida. Ele foi feito com o custo por venda que a gente imaginava em dezembro. Em janeiro, cada canal já mostrou o custo real, e a verba deveria seguir esse número, não o plano.

A planilha tem quatro colunas por canal:

1. Verba do mês
2. Custo por venda real, com a venda que voltou do CRM quando dá
3. A ação do mês: manter, reduzir, trocar criativo ou testar
4. Uma linha separada para a reserva de teste, sem meta de custo

A reserva é a parte que mais some quando o mês aperta. Sem ela, a conta só repete o que já faz, e o canal novo nunca tem chance de provar nada.

Como você decide a verba de cada canal na virada do mês?

#midiapaga #planejamento #performance #marketing"""

P4 = """Verba nova em conta torta escala o erro, e janeiro é quando a verba nova costuma chegar.

Muita empresa começa o ano aumentando o orçamento das campanhas que já estão no ar. Se a conta otimiza para a conversão errada, se os termos de pesquisa vazam verba ou se a página não entrega o que o anúncio promete, o aumento só deixa o problema maior e mais caro.

Antes de escalar, eu reviso cinco pontos:

1. A conversão da meta é a venda, ou a etapa mais perto dela
2. Os termos de pesquisa não estão pagando busca que não vende
3. A página entrega o que o anúncio promete
4. A verba está dividida por canal e pelo custo por venda de cada um
5. Os criativos têm critério para sair do ar

Na Ignit Agency, fazemos esse RAIO-X em contas de Google Ads e Meta Ads antes de qualquer aumento de verba. Se quiser que a gente olhe a sua antes de janeiro começar de verdade, comente RAIO-X que eu te chamo.

Qual desses cinco pontos você revisou por último?

#googleads #metaads #midiapaga #performance"""

P5 = """A Meta vai usar o que as pessoas conversam com o Muse para personalizar anúncios no Facebook e no Instagram, e o prazo já tem data.

Em 18 de dezembro, a Meta lançou o Interests, um conector do Muse, o assistente de IA dela. Segundo o post da Meta, citado pela PPC Land, ele envia aos outros apps um resumo de interesses e preferências de compra tirado das conversas, e não a conversa inteira. Para quem começa a usar o Muse e já tem perfil na Conta Meta, ele vem ligado. Quem já usa pode ligar ou desligar. A Meta diz que não vai usar esse resumo em anúncios antes de 31 de março.

O Muse fala português no Brasil desde 3 de dezembro, mas o post da Meta fala em "most regions" e não cita países. Para o Brasil, ainda é algo a confirmar.

Na minha leitura, a conversa com a IA vira mais um sinal de intenção dentro do anúncio, e um sinal que a própria pessoa declarou. Até abril, eu deixaria a casa pronta:

1. Página do produto respondendo o que a pessoa pergunta à IA: preço, prazo e troca
2. Catálogo com título, foto e preço iguais aos da página
3. A partir de abril, teste com grupo de comparação e a data anotada no painel

Você deixaria a IA contar seus interesses para os anúncios?

#metaads #ia #midiapaga #marketing"""
C5 = """Fonte: PPC Land, 20/12/2026, sobre o post da Meta de 18/12 no blog do Muse: https://ppc.land/muse-chat-summaries-head-to-instagram-with-ads-no-earlier-than-march-31/"""

ART_T = "Como eu monto o orçamento de mídia do ano"
ART = """Como eu monto o orçamento de mídia do ano

Muito orçamento de mídia nasce de uma porcentagem do faturamento. Alguém define que o marketing fica com um tanto do que a empresa vende, e a mídia recebe uma fatia disso. É simples de aprovar e difícil de defender em março, quando o resultado não vem e ninguém sabe dizer se faltou verba ou se a verba foi mal usada.

Eu prefiro montar o orçamento de trás para frente. Começo pela meta de vendas e chego na verba. Todos os números deste texto são ilustrativos, para mostrar a conta.

Por que começar pela venda

A verba de mídia compra vendas a um certo custo. Se eu sei quantas vendas a empresa precisa da mídia e quanto ela pode pagar por cada uma, a verba sai quase sozinha. O contrário não funciona: uma verba definida antes não diz quantas vendas deveria trazer.

Começar pela venda também muda a conversa com a diretoria. Em vez de discutir se 5% ou 8% do faturamento é muito, a discussão passa a ser quantas vendas a mídia precisa entregar e a que custo. Essa conversa tem resposta.

Passo 1: a meta de vendas que vem da mídia

Nem toda venda vem da mídia paga. Parte vem de cliente que volta sozinho, de indicação, de busca pela marca. Por isso, eu separo a meta total da parte que a mídia precisa trazer. Num exemplo ilustrativo, se a empresa quer 4.000 vendas no ano e o histórico mostra que 60% vieram da mídia, a meta da mídia é 2.400.

Passo 2: o custo por venda aceitável

O custo aceitável vem da margem, não do que a plataforma mostra hoje. Eu olho quanto sobra de cada venda depois do custo do produto, do frete e dos impostos, e quanto a empresa topa investir para conquistar aquela venda. Se existe recompra, o valor do cliente ao longo do tempo entra na conta. No exemplo, digamos que a resposta seja R$ 90 por venda.

Para 2027, eu colocaria dois ajustes nessa linha. A partir de 1º de janeiro, o Google passa a cobrar um ajuste de 2,9% sobre a mídia faturada no Brasil. E a partir de abril começa a cobrança da Cide-Digital sobre as grandes plataformas, sem nenhuma delas ter dito até agora se vai repassar. Eu montaria um cenário com a mídia um pouco mais cara a partir de abril.

Passo 3: a verba

Com os dois números, a verba aparece: 2.400 vendas vezes R$ 90 dá R$ 216 mil no ano. Antes de aprovar, eu confiro se o custo de R$ 90 é realista para os canais que a empresa usa, olhando o histórico de cada um. Se o histórico mostra R$ 130, ou a meta cai, ou o custo aceitável sobe, ou alguma coisa na conta precisa melhorar, como a página ou a conversão.

Passo 4: a capacidade de atendimento

Esse passo é o que mais fica de fora. Se a mídia traz contatos e o time comercial só consegue atender metade, a verba extra vira lead esquecido. Eu pergunto quantos contatos o time atende por mês e ajusto a distribuição da verba ao longo do ano para não passar desse limite.

Passo 5: a reserva de teste

Eu separo uma parte do orçamento, algo como 10%, para testar canal, formato ou público novo. Essa reserva não tem a mesma meta de custo do resto, porque teste ainda não sabe quanto custa. Sem ela, a conta repete o que já faz, e a empresa descobre o canal novo depois do concorrente.

Distribuir pelo ano

O orçamento anual não se divide em doze partes iguais. Eu distribuo pelo calendário de vendas da empresa, com mais verba nos meses fortes e nas datas que importam para o setor. E reviso todo mês, porque o custo real de cada canal sempre se afasta do plano.

O roteiro em cinco linhas

1. Meta de vendas que precisa vir da mídia
2. Custo por venda aceitável, a partir da margem
3. Verba, conferida com o histórico de cada canal
4. Limite de atendimento do time comercial
5. Reserva de teste separada, sem meta de custo

O orçamento feito assim não fica certo para sempre. Mas, quando o resultado de março não vier, dá para saber onde a conta errou.

Na sua empresa, o orçamento de mídia de 2027 começou pela venda ou pela porcentagem?"""
ARTF = ""

INV = re.compile("[\u00ad\u180e\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff]")
def limpa(t): return INV.sub("", t)

POSTS = [
 dict(data="2026-12-28", formato="carrossel", tema="GA4 cruza tráfego com Google Trends (Ask Advisor)", midia="gat_o-trafego-caiu-ou-a-procura.pdf",
      documentTitle="O tráfego caiu ou a procura caiu?", texto=P1, primeiro_comentario=C1),
 dict(data="2026-12-29", formato="estatico", tema="Visa x Cielo: qual número do fim de ano vale", midia="p_numeros.png", documentTitle=None, texto=P2, primeiro_comentario=C2),
 dict(data="2026-12-30", formato="video", tema="A planilha de verba da virada do mês (método)", midia="p_verba_motion.mp4", documentTitle=None, texto=P3, primeiro_comentario=""),
 dict(data="2026-12-31", formato="estatico", tema="Ignite: RAIO-X antes de escalar em janeiro", midia="p_raiox.png", documentTitle=None, texto=P4, primeiro_comentario=""),
 dict(data="2027-01-01", formato="carrossel", tema="Meta vai usar conversas do Muse em anúncios", midia="cms_conversa-vira-sinal.pdf",
      documentTitle="Conversas do Muse vão virar sinal de anúncio na Meta", texto=P5, primeiro_comentario=C5),
]
for p in POSTS:
    p["hora"] = "08:00"; p["texto"] = limpa(p["texto"]); p["primeiro_comentario"] = limpa(p["primeiro_comentario"])
agenda = dict(semana="2026-12-28", posts=POSTS,
              artigo=dict(data="2026-12-28", formato="artigo (publicação manual no LinkedIn)", titulo=ART_T, capa="art_capa.png",
                          texto=limpa(ART), fontes=limpa(ARTF)))
(HERE.parent / "agenda.json").write_text(json.dumps(agenda, ensure_ascii=False, indent=1))
if __name__ == "__main__":
    for p in POSTS:
        t = p["texto"]; print(p["data"], len(t), "chars", "—" in t, "–" in t)
    print("artigo palavras:", len(ART.split()), "—" in ART)
