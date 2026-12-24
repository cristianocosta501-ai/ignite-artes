"""Textos da semana 21 a 25/12/2026 e geração do agenda.json."""
import json, re, pathlib
HERE = pathlib.Path(__file__).resolve().parent

P1 = """Desde 16 de dezembro, o anúncio do Google pode aparecer dentro da resposta de IA, e não só em volta dela.

O Google anunciou que os anúncios nos Resumos de IA e no Modo IA chegaram ao Brasil e ao México. O post de Dan Taylor, executivo de anúncios do Google, foi direto: "Today: We're bringing ads in AI Mode and AI Overviews to users in Brazil and Mexico!". Segundo o Tecnoblog, entram anúncios de texto e de Shopping, marcados como "Patrocinado". Em alguns casos, o Gemini pode gerar um texto curto ligando o anúncio à pergunta, e esse texto o anunciante não edita.

A notícia não diz quais campanhas entram, se haverá relatório separado desse espaço nem como excluir. Enquanto isso não sai, na minha leitura, vale cuidar do que está sob o seu controle:

1. Feed do Merchant Center completo, com preço e prazo iguais aos da página
2. Termos de pesquisa lidos toda semana, de olho nas perguntas longas
3. A data de 16/12 anotada no painel, para comparar CTR e custo por venda antes e depois

Você já viu um anúncio dentro da resposta de IA do Google?

#googleads #midiapaga #ia #performance"""
C1 = """Fontes: Tecnoblog, 16/12/2026, "Google começa a exibir anúncios nos resumos de IA no Brasil": https://tecnoblog.net/noticias/google-comeca-a-exibir-anuncios-nos-resumos-de-ia-no-brasil/
Post de Dan Taylor (Google) no X, 16/12/2026: https://x.com/edantaylor/status/2133203151612264795"""

P2 = """Quando o varejista cria a campanha, compra a mídia e mede a venda, a conversa com o anunciante muda de lugar.

A Propmark contou em 15 de dezembro que o Mercado Ads e a Johnnie Walker lançaram uma campanha de verão feita em conjunto. A área Co-Branded Solutions do Mercado Ads fez a criação e o plano de mídia. Tem filme de 30 segundos, TV, digital e mídia exterior, além da mídia dentro da plataforma, que fala com 136 milhões de compradores. A ativação vai até janeiro, com produtos com até 40% de desconto.

Na minha leitura, é o retail media saindo da prateleira patrocinada e virando agência. Faz sentido, porque o varejista tem o dado de compra. Mas quem vende a mídia também mede a venda, e eu levaria três perguntas para o briefing:

1. Quanto da venda é incremental, e quanto viria só pelo desconto
2. Que dado volta para a marca depois da campanha
3. Como comparar o resultado com a mídia comprada fora do varejista

Você já recebeu uma proposta de mídia que vinha junto com a criação do varejista?

#retailmedia #varejo #midiapaga #marketing"""
C2 = """Fonte: Propmark, 15/12/2026, "Mercado Ads e Johnnie Walker lançam campanha conjunta para o verão": https://propmark.com.br/anunciantes/mercado-ads-e-johnnie-walker-lancam-campanha-conjunta-para-o-verao/"""

P3 = """Antes de montar o plano de janeiro, eu faço três perguntas sobre o ano que está acabando.

Em 2026, a régua mudou várias vezes no meio do caminho. Teve métrica nova, IA no Search Console, anúncio dentro da resposta de IA e, a partir de 1º de janeiro, o Google Ads 2,9% mais caro para quem é faturado no Brasil. Sem olhar para trás, o plano novo herda as dúvidas do antigo.

As três perguntas:

1. O que mudou o custo por venda, e em que data
2. Que teste deixou uma resposta clara, e qual ficou sem conclusão
3. Que verba não voltou, e por que ela continua no plano

A primeira é a que mais ajuda, porque separa o que foi decisão da conta do que foi mudança da plataforma. Para isso, as datas precisam estar anotadas no painel. Quem anota passa janeiro explicando o resultado. Quem não anota passa janeiro tentando lembrar.

Qual dessas três é a mais difícil de responder na sua conta?

#midiapaga #planejamento #performance #marketing"""

P4 = """Muita verba de mídia se perde depois do clique, numa página que ninguém olhou junto com o anúncio.

O anúncio promete preço e frete. A pessoa clica e encontra uma página lenta no celular, sem o preço no topo, com um formulário pedindo CPF para mandar uma dúvida. A campanha paga o clique, e a venda não acontece. No relatório, parece problema de público ou de lance.

Quando eu reviso uma conta, olho a página antes de mexer na campanha:

1. A oferta do anúncio aparece no topo da página
2. A página abre rápido no celular
3. O formulário pede só o que é preciso
4. A conversão que a conta otimiza é a venda, não só o clique no botão

Na Ignit Agency, a gente faz performance e também faz sites, justamente para olhar mídia e página juntas. Se quiser que a gente olhe o caminho do seu anúncio até a venda, comente RAIO-X que eu te chamo.

A sua página de destino foi revisada junto com a campanha deste ano?

#cro #landingpage #midiapaga #performance"""

P5 = """Desde 16 de dezembro, o Brasil tem uma contribuição de 5% sobre a receita das big techs, e a publicidade digital está na base.

A Cide-Digital virou a Lei nº 15.588, sancionada sem vetos em 15 de dezembro e publicada no Diário Oficial no dia seguinte. A alíquota é de 5% sobre a receita bruta mensal de publicidade, intermediação e uso de dados de brasileiros. Paga só o grupo que fatura pelo menos 750 milhões de euros no mundo, cerca de R$ 4,65 bilhões, e pelo menos R$ 100 milhões no Brasil nesses serviços. A cobrança começa em 1º de abril de 2027. A lei prevê redução de até 75% para quem usa muita mão de obra com carteira no Brasil, mas isso ainda depende de regulamento.

Um detalhe pesa para quem compra mídia: segundo o escritório Mattos Filho, a empresa brasileira que paga a uma plataforma no exterior deve reter e recolher a contribuição.

A cobrança é da plataforma. Até agora, não vi nenhuma plataforma dizer se vai repassar. Na minha leitura, o plano de 2027 já deveria ter:

1. Cenários de custo de mídia a partir de abril, sem repasse, com repasse parcial e com repasse total
2. Custo por venda acompanhado mês a mês, por plataforma, para ver o repasse cedo
3. A taxa de marketplace no cálculo de margem, porque intermediação também entra

E, se a fatura de mídia vem do exterior, uma conversa com o financeiro sobre a retenção antes de abril.

Você já colocou um cenário de repasse no plano de 2027?

#midiapaga #planejamento #bigtechs #marketing"""
C5 = """Fontes: Tecnoblog, 16/12/2026, "Começa a valer o novo imposto sobre big techs": https://tecnoblog.net/noticias/comeca-a-valer-o-novo-imposto-sobre-big-techs-veja-o-que-muda/
Mattos Filho, 16/12/2026, resumo da Lei nº 15.588/2026: https://www.mattosfilho.com.br/unico/cide-digital-regras-tributacao/"""

ART_T = "Como eu escolho a conversão que a conta otimiza"
ART = """Como eu escolho a conversão que a conta otimiza

Em Google Ads, Meta Ads e TikTok, a campanha automática procura mais pessoas parecidas com as que já converteram. Isso quer dizer que a conversão marcada como meta decide, na prática, para quem o anúncio vai aparecer. Escolher essa conversão é uma das decisões mais importantes da conta, e muitas vezes ela é tomada no dia da configuração e nunca mais revista.

Com o fim do ano, eu acho que é um bom momento para revisar. Em 2026 as plataformas mudaram bastante a forma de entregar anúncios, com mais automação e anúncios aparecendo até dentro das respostas de IA. Quanto mais a plataforma decide sozinha, mais peso tem o sinal que a gente manda para ela.

Por que a meta decide o público

A plataforma não sabe o que é uma venda boa para o seu negócio. Ela sabe o que você marcou como conversão. Se a conta otimiza para clique no botão do WhatsApp, a plataforma vai buscar gente que clica em botão de WhatsApp. Pode ser o seu cliente. Pode ser só quem clica em tudo.

O mesmo vale para formulário. Um formulário curto e fácil gera muito volume, e o algoritmo aprende rápido. Mas se metade dos contatos não atende o telefone, a conta está aprendendo a encontrar exatamente esse tipo de pessoa.

Por isso, eu não começo pela pergunta "qual conversão tem mais volume". Começo pela pergunta "qual conversão está mais perto do dinheiro e ainda tem volume suficiente para a plataforma aprender".

As etapas do caminho

Quase todo negócio tem uma sequência parecida, em exemplo ilustrativo: visita à página, clique no contato, formulário enviado, contato qualificado, proposta, venda. Cada etapa tem menos eventos que a anterior e mais valor por evento.

A conversão ideal é a mais funda possível. A conversão possível é a mais funda que ainda gera eventos suficientes. Na prática, a escolha fica entre essas duas.

O volume mínimo

As plataformas costumam recomendar um volume mínimo de conversões por campanha para o aprendizado funcionar bem. O número exato muda conforme a plataforma e o tipo de campanha, e vale conferir na central de ajuda de cada uma antes de decidir. Como regra de trabalho, eu olho quantos eventos a etapa gera por semana em cada campanha. Se a venda gera poucos eventos e a campanha fica instável, eu subo uma etapa, para o contato qualificado, por exemplo, e mantenho a venda como métrica de acompanhamento.

Também ajuda juntar campanhas. Muitas campanhas pequenas dividem os eventos e nenhuma aprende. Menos campanhas, cada uma com mais volume, costumam aprender mais rápido.

Devolver a venda para a plataforma

O melhor caminho, quando dá, é devolver para a plataforma o que aconteceu depois do clique. No Google Ads, isso é feito com importação de conversões offline ou conversões otimizadas para leads. Na Meta, com a API de Conversões. A ideia é a mesma: o CRM marca quem virou contato qualificado ou venda, e essa informação volta para a conta.

Isso exige uma coisa simples e muitas vezes esquecida: o identificador do clique ou o contato do lead precisa chegar ao CRM e ficar guardado. Sem isso, não há o que devolver. Antes de pensar em integração, eu confiro se o formulário e o WhatsApp guardam essa informação.

Quando eu devolvo a venda, também passo a usar o valor. Uma venda de valor alto e uma de valor baixo deixam de pesar igual, e a plataforma passa a procurar quem compra mais.

Quando trocar a conversão

Trocar a meta reinicia parte do aprendizado. Por isso, eu não troco a cada oscilação. Troco quando uma destas situações aparece:

1. O volume da conversão atual cresce, mas a venda não acompanha
2. A etapa mais funda passa a ter volume suficiente
3. O CRM começa a devolver dados de forma confiável

E quando troco, anoto a data no painel. O custo por conversão vai mudar, porque a conversão mudou. Sem a data, essa mudança vira uma discussão sobre desempenho que não tem nada a ver com desempenho.

Um roteiro curto para janeiro

Se eu tivesse que resumir em passos, seria assim:

1. Listar as etapas do caminho até a venda, com o volume semanal de cada uma
2. Escolher a etapa mais funda com volume suficiente por campanha
3. Conferir se o CRM guarda o identificador do clique ou o contato do lead
4. Planejar a devolução da venda para a plataforma
5. Anotar no painel a data de cada troca de meta

Nada disso depende de verba nova. Depende de decidir com cuidado o que a conta vai aprender em 2027.

Na sua conta, a conversão que a campanha otimiza hoje é a mesma que paga as contas?"""
ARTF = ""

INV = re.compile("[\u00ad\u180e\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff]")
def limpa(t): return INV.sub("", t)

POSTS = [
 dict(data="2026-12-21", formato="carrossel", tema="Anúncios na resposta de IA do Google chegam ao Brasil", midia="cia_anuncio-na-resposta-da-ia.pdf",
      documentTitle="Anúncios na resposta de IA do Google chegam ao Brasil", texto=P1, primeiro_comentario=C1),
 dict(data="2026-12-22", formato="estatico", tema="Mercado Ads faz a campanha da marca (retail media)", midia="p_varejo.png", documentTitle=None, texto=P2, primeiro_comentario=C2),
 dict(data="2026-12-23", formato="video", tema="3 perguntas antes de janeiro (método)", midia="p_retro_motion.mp4", documentTitle=None, texto=P3, primeiro_comentario=""),
 dict(data="2026-12-24", formato="estatico", tema="Ignite: o custo se perde depois do clique (RAIO-X)", midia="p_pagina.png", documentTitle=None, texto=P4, primeiro_comentario=""),
 dict(data="2026-12-25", formato="carrossel", tema="Cide-Digital: 5% sobre as big techs", midia="ccd_cide-digital-5.pdf",
      documentTitle="Cide-Digital: 5% sobre a publicidade das big techs", texto=P5, primeiro_comentario=C5),
]
for p in POSTS:
    p["hora"] = "08:00"; p["texto"] = limpa(p["texto"]); p["primeiro_comentario"] = limpa(p["primeiro_comentario"])
agenda = dict(semana="2026-12-21", posts=POSTS,
              artigo=dict(data="2026-12-21", formato="artigo (publicação manual no LinkedIn)", titulo=ART_T, capa="art_capa.png",
                          texto=limpa(ART), fontes=limpa(ARTF)))
(HERE.parent / "agenda.json").write_text(json.dumps(agenda, ensure_ascii=False, indent=1))
if __name__ == "__main__":
    for p in POSTS:
        t = p["texto"]; print(p["data"], len(t), "chars", "—" in t, "–" in t)
    print("artigo palavras:", len(ART.split()), "—" in ART)
