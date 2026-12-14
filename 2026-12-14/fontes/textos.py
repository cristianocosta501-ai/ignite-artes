"""Textos da semana 14 a 18/12/2026 e geração do agenda.json."""
import json, re, pathlib
HERE = pathlib.Path(__file__).resolve().parent

P1 = """A partir de 1º de janeiro, cada R$ 100 de mídia no Google Ads vão custar R$ 102,90 para quem é faturado no Brasil.

O Google publicou na Central de Ajuda o Ajuste Local de Preços de Anúncios. São 2,9% sobre os custos de publicidade no Google Ads e nas Reservas do YouTube, para contas faturadas pelo Google Brasil em reais. No pós-pago, o ajuste aparece em linha separada no extrato. No pré-pago, sai do saldo. IBS e CBS vêm à parte, calculados sobre o total já com o ajuste, e a alíquota ainda não foi definida.

Na minha leitura, o efeito prático é simples: a mesma verba compra menos mídia em janeiro, sem ninguém mexer no orçamento. Quem fecha o plano agora deveria fazer quatro contas:

1. Refazer o custo por venda aceitável com a mídia 2,9% mais cara
2. Separar no orçamento a linha do ajuste e a dos impostos
3. No pré-pago, prever que o saldo dura menos dias
4. Avisar o financeiro antes da primeira fatura

A sua planilha de janeiro já considera esse ajuste?

#googleads #midiapaga #performance #planejamento"""
C1 = """Fonte: Central de Ajuda do Google Ads, "Ajuste Local de Preços de Anúncios" (consultada em 10/12/2026): https://support.google.com/google-ads/answer/18857390?hl=pt-BR"""

P2 = """No Natal deste ano, 63% de quem vai comprar presente diz preferir a loja física, segundo pesquisa da Abecs com o Datafolha.

Os números saíram em 8 de dezembro. A projeção é de R$ 57,5 bilhões em presentes, com gasto médio de R$ 547, contra R$ 503 no ano passado. A loja online aparece com 43%, e as respostas se sobrepõem. No pagamento, o Pix lidera com 51% e o cartão vem com 46%. Entre quem prefere cartão, 71% querem parcelar.

É intenção declarada, e a matéria não traz amostra nem margem de erro. Mesmo assim, na minha leitura, ela muda o que a mídia da última semana antes do Natal precisa mostrar. Para quem tem loja física, eu priorizaria:

1. Anúncio com estoque da loja próxima e opção de retirada
2. Parcela e Pix no criativo, junto do preço
3. Visita à loja medida à parte da venda online
4. Perfil da empresa no Google com o horário de dezembro atualizado

Sem isso, a campanha medida só pela venda online vai parecer pior do que foi.

A sua mídia de Natal mede o que acontece dentro da loja?

#varejo #natal #midiapaga #googleads"""
C2 = """Fonte: Mercado&Consumo, 08/12/2026, "Varejo deve movimentar R$ 57,5 bilhões com presentes de Natal" (pesquisa Abecs e Datafolha): https://mercadoeconsumo.com.br/08/12/2026/noticias-varejo/varejo-deve-movimentar-r-575-bilhoes-com-presentes-de-natal/
A matéria não informa amostra, método nem margem de erro."""

P3 = """Uma conta de mídia bem nomeada se lê em cinco minutos, sem precisar de reunião.

Numa conta nova, o nome das campanhas diz muito antes de qualquer número. "Campanha 1 - cópia", "teste novo" e "BF final final" contam pouco sobre o que a campanha faz e menos ainda sobre o que ela deveria entregar. Na hora do relatório, alguém precisa lembrar de cabeça o que é cada coisa.

Por isso, defendo um padrão fixo, na mesma ordem, em todas as campanhas da conta:

1. Canal e tipo: Search, PMax, Meta
2. Objetivo: venda, lead ou marca
3. Público ou tema: marca, categoria, remarketing
4. Região, quando houver mais de uma
5. Mês de início, no formato ano e mês

Com esse padrão, um filtro no painel separa marca de não marca e venda de lead. O relatório deixa de depender da memória de quem montou a conta, e fica mais fácil ver quando duas campanhas disputam a mesma busca.

Qual é o nome mais confuso que você já encontrou numa conta de mídia?

#googleads #metaads #midiapaga #performance"""

P4 = """Um dashboard de mídia bom é o que o cliente abre sozinho, sem esperar o relatório do mês.

Muito painel nasce com 40 métricas, gráficos de todas as plataformas e nenhuma resposta. O cliente abre, não sabe o que olhar e volta a pedir a reunião. Na minha leitura, o painel útil responde a poucas perguntas, sempre no mesmo lugar:

1. Quanto foi investido e quanto voltou em vendas
2. Quanto custou cada venda ou cada cliente novo
3. Qual canal subiu ou caiu em relação ao mês anterior
4. O que mudou na conta, e em que data

A quarta parece detalhe e evita muita discussão. Uma queda de resultado com a data da mudança anotada vira uma conversa de cinco minutos.

Na Ignit Agency, dashboards e B.I. fazem parte do trabalho de performance, junto com a gestão de mídia. Se quiser que a gente olhe a sua conta e o painel que você usa hoje, comente RAIO-X que eu te chamo.

O seu painel de mídia responde a essas quatro perguntas?

#dashboard #bi #midiapaga #performance"""

P5 = """De janeiro a setembro, a internet ficou com a maior fatia da compra de mídia feita por agências no Brasil: 41,6%, contra 39,5% da TV.

Os números são do Painel Cenp-Meios, divulgados pela Propmark em 10 de dezembro. As 307 agências do painel compraram R$ 21,9 bilhões em mídia no período, alta de 12,8%. A internet somou R$ 9,1 bilhões e a TV, R$ 8,7 bilhões. Mídia exterior ficou com 13,4%, rádio com 3,6% e jornal com 1,3%.

Há um detalhe importante. O painel mede só o que passa por agência. A verba que o anunciante compra direto no Google, na Meta e no TikTok fica de fora, e é ali que está boa parte das contas médias e pequenas. Na minha leitura, a fatia real do digital é maior do que a do painel.

O que eu levo disso para o planejamento de 2027:

1. Mais verba no digital deixa o leilão mais disputado, então a meta de custo por venda precisa ser revista
2. TV e digital comparados pelo mesmo critério de resultado, sempre que der
3. Verba que não se mede por clique, como TV e exterior, com teste de incremento por praça

A sua verba de 2027 já está dividida por meio, ou ainda segue a divisão de 2026?

#midia #planejamento #midiapaga #marketing"""
C5 = """Fonte: Propmark, 10/12/2026, "Compra de mídia atinge R$ 21,9 bilhões, alta de 12,8%" (Painel Cenp-Meios, janeiro a setembro de 2026): https://propmark.com.br/agencias/compra-de-midia-atinge-r-219-bilhoes-alta-de-128/
O painel considera só a compra feita pelas agências participantes."""

ART_T = "A resposta da IA virou prateleira"
ART = """A resposta da IA virou prateleira

Quando o consumidor pergunta para uma IA qual produto comprar, a resposta mostra duas ou três opções. A loja que não está nessa lista não entra na comparação, por melhor que seja o anúncio dela.

Até pouco tempo, isso parecia conversa de futuro. Nas últimas semanas, virou notícia de varejo brasileiro.

O que mudou em dezembro

Em 3 de dezembro, a Meta liberou no Brasil a versão em português do Muse, o agente pessoal dela. Segundo a Meta, ele compara preços, acompanha pedidos e compra ingressos, inclusive pelo WhatsApp. A lista de parceiros da primeira fase tem mais de 20 empresas, entre elas Magazine Luiza, Shopee, Lojas Renner, Grupo Boticário, Riachuelo e Grupo Carrefour.

Em 8 de dezembro, a OpenAI começou a testar no Brasil os agentes patrocinados no ChatGPT. O anúncio abre uma conversa com o agente da marca. Nos exemplos divulgados, a Electrolux compara eletrodomésticos e leva à página do produto, e a Localiza compara veículos e leva à reserva. Os anúncios aparecem identificados e separados da resposta do ChatGPT.

No mesmo período, um executivo do Google disse em entrevista que a empresa quer "reinventar" a experiência de anúncios na busca. Não há cronograma nem formato confirmado. Mesmo assim, a direção das três empresas é a mesma: a decisão de compra começa numa conversa, e o clique vem depois, quando vem.

Por que eu chamo isso de prateleira

No supermercado, a marca paga para ficar na altura dos olhos, mas também precisa ter produto, embalagem e preço que convençam ali, na frente do cliente. A resposta da IA funciona parecido. O espaço é pequeno, a comparação é direta e o critério mistura preço, avaliação, prazo e política de troca.

A diferença é que, na resposta da IA, boa parte desse critério vem do que a própria loja publica. A IA lê a página do produto, o feed, as avaliações e as informações de entrega. Se a política de troca não está na página, ela não entra na comparação. Se o feed traz um preço e a página mostra outro, a loja perde confiança na resposta.

Na Black Friday deste ano, o Google contou que a busca por "política de devolução para pedidos online" cresceu mais de 5.000% e que perguntas do tipo "isso é uma boa oferta?" cresceram 190% no app Gemini. São números sem volume absoluto e sem país. Ainda assim, mostram o comprador perguntando antes de clicar.

O que a mídia consegue fazer, e o que não consegue

Na minha leitura, a mídia paga vai ter espaço dentro dessas conversas. O teste do ChatGPT já mostra isso. Mas mídia sozinha não compra a posição na resposta orgânica da IA, e não resolve página fraca. Um anúncio caro que leva para uma página sem prazo de entrega perde para a loja que respondeu tudo.

Por isso, antes de discutir verba para os novos formatos, eu olharia quatro coisas:

1. Feed de produto completo e igual à página: preço, estoque, frete e prazo
2. Política de troca e devolução visível na página do produto, não só no rodapé
3. Avaliações reais, em volume, nos produtos que mais vendem
4. Respostas claras para as dúvidas que travam a compra, escritas na página

Nada disso é novo. É o básico de e-commerce que muita loja deixou para depois porque o anúncio compensava. A diferença é que, numa resposta de IA, o básico malfeito tira a loja da comparação antes de o anúncio ter chance.

Como eu mediria

Os novos formatos ainda não têm métrica padrão. Se eu fosse testar o agente patrocinado ou o anúncio em resposta de IA, definiria a conversão antes de ligar a campanha e manteria um grupo de comparação. Também separaria no GA4 e no CRM o tráfego que vem dessas conversas, para não misturar com a busca comum.

O resto é acompanhar. Os formatos estão em teste e as regras devem mudar ao longo de 2027. O que não muda é que a IA responde com o que encontra. Quem cuida da página e do feed agora chega aos novos formatos com vantagem.

Na sua loja, quem cuida hoje do que a IA lê sobre os seus produtos?"""

ARTF = """Fontes: Meio & Mensagem, 03/12/2026 (Muse no Brasil): https://www.meioemensagem.com.br/midia/muse-chega-ao-brasil-como-e-o-agente-pessoal-da-meta
Propmark, 08/12/2026 (agentes patrocinados no ChatGPT): https://propmark.com.br/digital/anunciantes-iniciam-testes-com-agentes-de-ia-no-chatgpt/
MediaPost via Yahoo Finance, 09/12/2026 (Google e anúncios de busca): https://finance.yahoo.com/media-advertising/articles/google-sets-reinvent-search-ad-193002449.html
Google, The Keyword, 30/11/2026 (tendências da Black Friday): https://blog.google/products-and-platforms/products/shopping/black-friday-trends-2026/"""

INV = re.compile("[­᠎​-‏‪-‮⁠-⁯﻿]")
def limpa(t): return INV.sub("", t)

POSTS = [
 dict(data="2026-12-14", formato="carrossel", tema="Google Ads 2,9% mais caro em janeiro", midia="cg_google-ads-29-janeiro.pdf",
      documentTitle="Google Ads 2,9% mais caro a partir de janeiro", texto=P1, primeiro_comentario=C1),
 dict(data="2026-12-15", formato="estatico", tema="Natal: 63% preferem a loja física", midia="p_natal.png", documentTitle=None, texto=P2, primeiro_comentario=C2),
 dict(data="2026-12-16", formato="estatico", tema="Nome de campanha que se explica sozinho", midia="p_nomes.png", documentTitle=None, texto=P3, primeiro_comentario=""),
 dict(data="2026-12-17", formato="video", tema="Ignite: o painel que o cliente abre sozinho (RAIO-X)", midia="p_painel_motion.mp4", documentTitle=None, texto=P4, primeiro_comentario=""),
 dict(data="2026-12-18", formato="carrossel", tema="Internet passou a TV na compra de mídia (Cenp-Meios)", midia="cmd_internet-passou-a-tv.pdf",
      documentTitle="Internet passou a TV na compra de mídia", texto=P5, primeiro_comentario=C5),
]
for p in POSTS:
    p["hora"] = "08:00"; p["texto"] = limpa(p["texto"]); p["primeiro_comentario"] = limpa(p["primeiro_comentario"])
agenda = dict(semana="2026-12-14", posts=POSTS,
              artigo=dict(data="2026-12-14", formato="artigo (publicação manual no LinkedIn)", titulo=ART_T, capa="art_capa.png",
                          texto=limpa(ART), fontes=limpa(ARTF)))
(HERE.parent / "agenda.json").write_text(json.dumps(agenda, ensure_ascii=False, indent=1))
if __name__ == "__main__":
    for p in POSTS:
        t = p["texto"]; print(p["data"], len(t), "chars", "—" in t, "–" in t)
    print("artigo palavras:", len(ART.split()), "—" in ART)
