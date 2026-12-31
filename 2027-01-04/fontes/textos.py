"""Textos da semana 04 a 08/01/2027 e agenda.json."""
import json, re, pathlib
HERE = pathlib.Path(__file__).resolve().parent

P1 = """O Gemini já consegue pausar campanha e mudar orçamento no Google Ads, e isso muda quem mexe na verba.

A Ajuda do Google Ads descreve o recurso: em contas elegíveis, o chat do Gemini pausa ou retoma campanhas e ajusta o orçamento diário. Antes de aplicar, ele lista o que vai mudar e pede confirmação, e a alteração aparece no histórico de alterações da conta. Só funciona com conta Google pessoal ligada ao Google Ads; conta de trabalho ou de escola fica de fora. Quem tem acesso padrão ou de administrador edita; quem tem somente leitura, não. Segundo o The Keyword, por enquanto só em inglês, e desconectar o Gemini não desfaz o que já foi confirmado.

Na minha leitura, a pergunta deixou de ser se a IA vai mexer na conta. A pergunta é quem pode pedir, e quem confere depois. Antes de alguém da equipe conectar, eu faria três coisas:

1. Revisar os acessos da conta e tirar quem não deveria editar
2. Escrever uma regra de confirmação: até quanto de orçamento o gestor muda sozinho, e o que precisa ser combinado com o cliente
3. Abrir o histórico de alterações toda segunda e perguntar quem pediu cada mudança

Quem pode mexer na verba da sua conta pelo chat?

#googleads #ia #midiapaga #performance"""
C1 = """Fontes: Ajuda do Google Ads, conexão com o Gemini: https://support.google.com/google-ads/answer/18990798
The Keyword, 29/12/2026: https://thekeyword.co/news/gemini-google-ads-campaign-changes"""

P2 = """O e-commerce brasileiro vendeu mais pedidos em dezembro, mas cada pedido ficou menor.

Segundo a projeção da Confi com base na Neotrust, publicada pelo Mercado & Consumo em 28 de dezembro, o e-commerce deve fechar dezembro com R$ 39,8 bilhões, alta de 14,5%. No medido de 1 a 16 de dezembro, os pedidos cresceram 34,2% e o faturamento, 14,8%. O valor médio por produto caiu 5,8%. Pela minha conta, com esses números, o faturamento por pedido ficou cerca de 14% menor que no mesmo período de 2025.

Isso pesa em quem mede a mídia só por ROAS. Se a conta traz mais pedidos, com cesta menor e o mesmo custo por pedido, o ROAS cai, mesmo que a aquisição não tenha piorado. Na reunião de janeiro, parece que a mídia ficou pior, quando o que mudou foi o tamanho da compra.

Antes de fechar a meta de 2027, eu olharia três números lado a lado:

1. Custo por pedido, e não só retorno sobre o gasto
2. Faturamento por pedido, mês a mês
3. Recompra de quem entrou com pedido pequeno

Na sua conta, o pedido de dezembro ficou menor?

#ecommerce #varejo #midiapaga #performance"""
C2 = """Fonte: Mercado & Consumo, 28/12/2026 (projeção Confi/Neotrust com E-Commerce Brasil): https://mercadoeconsumo.com.br/28/12/2026/ecommerce/vendas-do-e-commerce-devem-crescer-145-em-dezembro-e-atingir-r-398-bilhoes/
O faturamento por pedido é uma conta minha a partir dos números de 1 a 16/12."""

P3 = """Toda segunda, eu abro o relatório de termos de pesquisa antes de qualquer outra tela da conta.

É ali que a verba de uma campanha de pesquisa vaza primeiro. Com correspondência ampla e automação de palavras-chave, o anúncio aparece para buscas que ninguém escolheu, e algumas delas gastam sem vender. Não precisa de auditoria longa para achar isso. Dez minutos, sempre na mesma ordem, resolvem a maior parte:

1. Filtrar os últimos 7 dias e ordenar por custo
2. Marcar os termos que gastaram e não converteram
3. Negativar o que não tem chance de virar venda, como "grátis" ou "vaga"
4. Transformar em palavra-chave o termo que converteu e ainda não tinha nome próprio na conta

O vídeo usa um relatório ilustrativo, mas a ordem é a mesma em qualquer conta.

Quanto tempo faz que você abriu o relatório de termos?

#googleads #midiapaga #performance #marketing"""

P4 = """Uma pesquisa da Tag, empresa de produção de conteúdo do grupo Dentsu, ouviu 1.950 decisores de marketing em 14 mercados, Brasil incluído. Segundo a Propmark, 77% disseram que modelos de agência que separam criação, mídia, dados e produção fazem o conteúdo render menos. E 71% disseram não conseguir avaliar direito a relação entre custo e retorno das iniciativas.

Os dois números conversam. Quando quem cria a peça não vê o custo por venda dela, o próximo criativo nasce do gosto, e não do resultado. E quando quem compra a mídia não fala com quem cria, o criativo que cansou fica no ar porque ninguém pediu outro.

Na minha leitura, o pedido de criativo deveria sair do painel de mídia: qual peça escalar, qual precisa de gancho novo e qual sai do ar.

Na Ignit Agency, performance, criação e dashboards fazem parte do mesmo trabalho. Se quiser que a gente olhe a sua conta e os criativos que estão no ar, comente RAIO-X que eu te chamo.

Na sua empresa, quem pede o próximo criativo?

#criativos #midiapaga #performance #marketing"""
C4 = """Fonte: Propmark, 24/12/2026, sobre o estudo "Tag Content Operations Playbook 2027": https://propmark.com.br/mercado/71-dos-lideres-de-marketing-nao-sabem-medir-retorno-de-conteudo/"""

P5 = """Nos Estados Unidos, já dá para comprar um produto direto no anúncio do YouTube, sem passar pelo site da loja.

O Google anunciou em 10 de dezembro que o checkout pelo Universal Commerce Protocol, o UCP, chegou aos anúncios do YouTube. Segundo a PPC Land, vale para campanhas Demand Gen e Performance Max, compradas pelo Google Ads ou pelo Display & Video 360, no celular e na TV conectada. A loja precisa de feed ativo no Merchant Center, entrar no UCP e marcar os produtos como elegíveis. O pagamento é pelo Google Pay, e a loja continua sendo a vendedora. Por enquanto, só nos EUA, sem data para outros países. O Google não divulgou taxa, resultados nem como a compra aparece na conversão.

Na minha leitura, se a compra acontece no anúncio, o feed vira a vitrine e o caixa. Preço, frete e estoque errados no feed deixam de ser detalhe técnico. Mesmo sem data para o Brasil, eu já faria três coisas:

1. Conferir se preço, frete e estoque do feed batem com a página
2. Perguntar à plataforma da loja se ela vai ter o UCP
3. Quando chegar, separar a venda feita no anúncio em linha própria no painel, antes de comparar com o site

Você compraria sem sair do anúncio?

#youtube #ecommerce #googleads #midiapaga"""
C5 = """Fonte: PPC Land, 15/12/2026, sobre o post do Google de 10/12: https://ppc.land/google-puts-checkout-inside-us-youtube-ads-on-phones-and-tvs/"""

ART_T = "Conta pequena em 2027: por onde eu começaria"
ART = """Conta pequena em 2027: por onde eu começaria

Muita empresa começa o ano com pouca verba de mídia e uma lista grande de canais. Google, Meta, TikTok, LinkedIn, YouTube, influenciador. Com algo como R$ 3 mil por mês, essa lista vira o primeiro problema, porque a verba dividida em cinco frentes não junta dado suficiente em nenhuma. Por isso, para conta pequena, eu acho que a primeira decisão de 2027 é o que não fazer.

Os números deste texto são ilustrativos. O que vale é a ordem das decisões.

Por que menos frentes

Toda plataforma de mídia aprende com volume. Uma campanha que gera poucas conversões por mês não dá ao algoritmo, nem a quem gerencia a conta, informação para saber o que funciona. Com R$ 3 mil divididos em cinco canais, cada um recebe R$ 600, e nenhum chega ao volume em que a leitura fica confiável. Com os mesmos R$ 3 mil num canal, em três meses existe um histórico de verdade para decidir.

Passo 1: um canal, onde a procura já existe

Eu começaria pelo canal em que o cliente já está procurando. Para negócio local e serviço, quase sempre é a busca do Google, porque a pessoa já digitou o problema. Para produto que precisa ser mostrado antes de ser procurado, o Meta pode fazer mais sentido. A pergunta é onde a demanda já existe, e não onde o concorrente está.

Passo 2: uma conversão, a mais perto da venda

Conta pequena não pode otimizar para clique ou visita. Eu escolho uma conversão, a mais perto da venda que dá para medir: o formulário enviado, a conversa no WhatsApp iniciada, a ligação acima de um certo tempo. E confiro se ela está registrada direito antes de ligar a campanha. Com pouca verba, uma conversão contada errado decide o mês inteiro.

Passo 3: uma rotina curta toda semana

Conta pequena não precisa de relatório longo. Precisa de 30 minutos por semana, sempre na mesma ordem: termos de pesquisa ou comentários dos anúncios, custo por conversão da semana, e o que mudar. Um caderno com a data de cada mudança ajuda mais do que um painel bonito, porque mostra o que causou o quê.

Passo 4: o segundo canal só depois de 90 dias

Depois de uns três meses no primeiro canal, já dá para saber quanto custa uma venda ali. Aí faz sentido testar um segundo canal, com uma parte pequena da verba e meta própria. Se o segundo canal entra antes disso, fica impossível dizer qual dos dois funcionou.

O que eu deixaria para depois

Eu deixaria para depois a campanha de marca sem procura, o canal novo porque está na moda, o vídeo caro antes de saber qual mensagem vende e a ferramenta paga que só mostra o que a plataforma já mostra de graça. Nada disso é ruim. Só não é a primeira coisa.

O roteiro em quatro linhas

1. Um canal, onde a procura já existe
2. Uma conversão, a mais perto da venda, conferida antes de começar
3. Trinta minutos por semana, sempre na mesma ordem
4. O segundo canal só depois de 90 dias, com verba e meta próprias

Conta pequena cresce quando cada real gasto ensina alguma coisa. Com menos frentes, o aprendizado chega antes, e a verba de 2028 tem argumento para crescer.

Se a sua verba fosse de R$ 3 mil por mês, por qual canal você começaria?"""
ARTF = ""

INV = re.compile("[\u00ad\u180e\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff]")
def limpa(t): return INV.sub("", t)

POSTS = [
 dict(data="2027-01-04", formato="carrossel", tema="Gemini pausa campanha e muda orçamento no Google Ads", midia="gem_a-ia-ja-mexe-na-verba.pdf",
      documentTitle="A IA já mexe na verba do Google Ads", texto=P1, primeiro_comentario=C1),
 dict(data="2027-01-05", formato="estatico", tema="Mais pedidos, pedido menor (e-commerce em dezembro)", midia="p_pedidos.png", documentTitle=None, texto=P2, primeiro_comentario=C2),
 dict(data="2027-01-06", formato="video", tema="Termos de pesquisa em 10 minutos (método)", midia="p_termos_motion.mp4", documentTitle=None, texto=P3, primeiro_comentario=""),
 dict(data="2027-01-07", formato="estatico", tema="Ignite: criação e mídia na mesma mesa", midia="p_mesa.png", documentTitle=None, texto=P4, primeiro_comentario=C4),
 dict(data="2027-01-08", formato="carrossel", tema="Checkout dentro do anúncio do YouTube (EUA)", midia="yt_comprou-no-anuncio.pdf",
      documentTitle="Comprar sem sair do anúncio do YouTube", texto=P5, primeiro_comentario=C5),
]
for p in POSTS:
    p["hora"] = "08:00"; p["texto"] = limpa(p["texto"]); p["primeiro_comentario"] = limpa(p["primeiro_comentario"])
agenda = dict(semana="2027-01-04", posts=POSTS,
              artigo=dict(data="2027-01-04", formato="artigo (publicação manual no LinkedIn)", titulo=ART_T, capa="art_capa.png",
                          texto=limpa(ART), fontes=limpa(ARTF)))
(HERE.parent / "agenda.json").write_text(json.dumps(agenda, ensure_ascii=False, indent=1))
if __name__ == "__main__":
    for p in POSTS:
        t = p["texto"]; print(p["data"], len(t), "chars", "—" in t, "–" in t)
    print("artigo palavras:", len(ART.split()), "—" in ART)
