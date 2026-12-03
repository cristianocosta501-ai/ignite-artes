"""Textos da semana 07 a 11/12/2026 e geração do agenda.json."""
import json, re, pathlib
HERE = pathlib.Path(__file__).resolve().parent

P1 = """O Search Console passou a mostrar quantos cliques a resposta de IA do Google manda para o seu site.

O anúncio saiu em 1º de dezembro, no blog do Google para desenvolvedores. Os relatórios de recursos de IA generativa, que cobrem os AI Overviews e o Modo IA, ganharam cliques e CTR médio. Até agora, mostravam só impressões.

Há limites. As consultas não aparecem uma a uma, por privacidade. Elas vêm agrupadas por assunto, e os grupos de consultas chegam aos poucos. A parcela de impressões em IA aparece em cinco faixas de 20 pontos, só para grupos com mais de 100 impressões.

Na minha leitura, é a primeira vez que dá para ver, no próprio site, se a resposta de IA tira ou traz clique. Antes de mover verba de busca paga para cobrir o orgânico, eu faria quatro coisas:

1. Comparar o CTR dos recursos de IA com o da busca comum, por grupo de assunto
2. Separar os grupos que vendem dos que só trazem visita
3. Ver onde o anúncio já aparece nas mesmas consultas
4. Reservar verba só onde o clique caiu e a consulta vende

Você já abriu esse relatório no Search Console do seu site?

#seo #googleads #midiapaga #growth"""
C1 = """Fonte: Google Search Central Blog, 01/12/2026, "Deeper insights into your Search generative AI and property group performance in Search Console": https://developers.google.com/search/blog/2026/12/search-generative-ai-insights"""

P2 = """Na Black Friday, a busca por "política de devolução para pedidos online" cresceu mais de 5.000% em um ano, segundo o Google.

Os dados saíram no blog do Google em 30 de novembro, assinados pela vice-presidente de varejo da empresa. No app Gemini, os pedidos do tipo "isso é uma boa oferta?" cresceram 190% sobre a Black Friday anterior. "Vale a pena" subiu 165% e "é confiável" subiu 160%. Na busca, "retirada no mesmo dia" cresceu 110%.

O post não informa país nem volume absoluto, e termo muito específico cresce muito a partir de base pequena. Mesmo assim, a direção é clara: o comprador pergunta antes de clicar, e cada vez mais pergunta para a IA.

Na minha leitura, isso muda o que a mídia precisa entregar antes do Natal. A IA monta a resposta com o que encontra na página e no feed da loja. O próprio Google recomenda manter a informação de produto correta para isso. O que eu conferiria nesta semana:

1. Política de troca e devolução visível na página do produto
2. Prazo de entrega e retirada informados no feed do Merchant Center
3. Preço e estoque do feed batendo com a página
4. Avaliações de produto ativas, onde a loja tem

A sua loja deixa a política de troca a um clique do botão de comprar?

#ecommerce #googleads #midiapaga #blackfriday"""
C2 = """Fonte: Google, The Keyword, 30/11/2026, "What this year's Black Friday trends say about how people shop" (Courtney Rose, VP de Varejo): https://blog.google/products-and-platforms/products/shopping/black-friday-trends-2026/
Comparações ano contra ano; o post não informa país, volume absoluto nem método."""

P3 = """Com público aberto no Meta Ads, quem escolhe para quem o anúncio aparece é, em boa parte, o criativo.

Na minha leitura, a segmentação detalhada perdeu peso. A plataforma entrega para quem reage à peça. Um vídeo que fala de preço atrai quem compara preço. Um que mostra o produto em uso atrai quem ainda está entendendo o problema.

Por isso, quando monto os testes de uma conta, separo os criativos por ângulo, além do formato:

1. Dor: a situação que o cliente quer resolver
2. Prova: o produto funcionando, depoimento real ou número verificado
3. Oferta: preço, condição e prazo
4. Objeção: a dúvida que trava a compra, respondida

Cada ângulo roda com o mesmo público aberto e a mesma meta. O que muda é a peça. Depois de duas semanas, olho o custo por venda e quem comprou em cada um. Às vezes o ângulo que vence traz um cliente diferente do que a empresa imaginava, e isso também orienta o próximo teste.

No vídeo, os quatro ângulos lado a lado.

Na sua conta, os testes de criativo mudam o ângulo ou só o formato da peça?

#metaads #criativos #midiapaga #performance"""

P4 = """A verba de janeiro se decide na primeira quinzena de dezembro, e quase sempre com pressa.

Depois do Natal, parte do time está de folga, o cliente quer resultado na primeira semana do ano e a conta recomeça sem plano. Por isso, antes de fechar o primeiro trimestre, eu respondo quatro perguntas com os dados do último:

1. O que escalar: campanha com custo por venda estável e espaço de público
2. O que cortar: o que só vendeu com o desconto da Black Friday
3. O que testar: um ângulo de criativo ou um canal novo, com prazo e critério de corte
4. Quanto reservar para teste, separado da verba que precisa render

Sem essas respostas, janeiro vira um mês de reaprender a conta com a verba cheia.

Na Ignit Agency, o RAIO-X é a auditoria de conta que levanta esses dados antes do planejamento. Se quiser que a gente olhe a sua conta antes de fechar a verba de janeiro, comente RAIO-X que eu te chamo.

A verba de janeiro da sua empresa já está definida?

#planejamento #midiapaga #ignitagency #growth"""

P5 = """Com R$1 mil por mês e só Google Ads, as marcações de consulta da Angiclin subiram 49%.

No mesmo trabalho, os contatos para consulta cresceram 63%. Um canal, uma conta e um orçamento pequeno.

O que eu levo desse resultado é a métrica que importa. Em clínica, quem paga a conta é a consulta marcada. Clique e visita ajudam a ler a campanha, mas não decidem nada sozinhos.

Para qualquer conta com verba desse tamanho, o que eu defendo:

1. Medir a marcação como conversão principal, e deixar a visita ao site como secundária
2. Concentrar a verba nas buscas de quem já procura a consulta
3. Restringir a região ao raio de onde o paciente realmente vem
4. Revisar toda semana os termos e horários que gastam sem marcar

Com R$1 mil, cada busca errada pesa no fim do mês.

No carrossel, os números e o passo a passo.

Qual é a conversão principal da sua conta hoje: visita, contato ou marcação?

#googleads #saude #midiapaga #performance"""

ART_T = "Growth é rotina de teste"
ART = """Growth é rotina de teste

A maioria das empresas que diz fazer growth não tem um calendário de testes. Tem ideias, tem campanha nova todo mês e tem alguém que "testa coisas". O que falta é a rotina que transforma essas tentativas em aprendizado.

Na minha leitura, o que define growth é a cadência: hipótese, prazo, critério de corte e registro. Sem isso, a empresa troca de criativo, de público e de canal o tempo todo e, no fim do trimestre, não sabe dizer o que funcionou.

Ação isolada e teste

Uma ação isolada é trocar o criativo porque o CPA subiu. Um teste é trocar o criativo com uma pergunta definida antes: este ângulo de oferta vende mais barato que o ângulo de prova, para o mesmo público?

A diferença parece pequena, mas muda o que sobra no fim. A ação isolada deixa um resultado. O teste deixa uma resposta que serve para as próximas decisões.

O modelo de hipótese que eu uso

Toda hipótese que entra no calendário precisa caber numa frase com quatro partes:

1. O que vou mudar
2. Qual métrica deve mexer
3. Quanto ela precisa mexer para eu considerar que funcionou
4. Em quanto tempo

Exemplo ilustrativo: "Se eu trocar a página de destino por uma versão com o preço acima da dobra, a taxa de conversão do clique em lead sobe pelo menos 15% em três semanas, com a mesma verba."

Se a hipótese não cabe nessa frase, ela ainda é uma ideia. Vale anotar, mas ainda não vale verba.

O critério de corte vem antes

Um erro comum é decidir o critério depois de ver o resultado. Quando o número sai, sempre aparece um motivo para estender o teste ou para declarar vitória com um dado parcial.

Por isso, defino três coisas antes de o teste começar:

1. O volume mínimo para ler o resultado, contado em conversões e não em dias
2. O limite de gasto, a partir do qual o teste para mesmo sem resposta
3. O que acontece em cada cenário: escalar, ajustar ou encerrar

Em mídia paga, o volume mínimo costuma ser o ponto que mais pesa. Com poucas conversões por semana, um teste de criativo pode levar um mês para dizer alguma coisa. Nesse caso, prefiro testar uma variável de cada vez e com diferença grande entre as versões, para o sinal aparecer antes.

Onde registrar o que foi aprendido

Teste sem registro se perde na primeira troca de pessoa no time. O registro não precisa de ferramenta especial. Uma planilha com estas colunas resolve:

1. Data de início e de fim
2. Hipótese, na frase de quatro partes
3. Resultado, com o número
4. Decisão tomada
5. O que esse resultado muda nos próximos testes

A última coluna é a mais importante e a mais esquecida. É ela que faz o próximo teste começar de um ponto melhor que o anterior.

Um mês de testes em mídia paga

Um calendário possível para uma conta com volume médio, como exemplo ilustrativo:

Semana 1: teste de ângulo de criativo no Meta Ads, dor contra oferta, com o mesmo público aberto.
Semana 2: primeira leitura do teste de criativo e início de um teste de página de destino no Google Ads.
Semana 3: decisão sobre o criativo e ajuste da verba entre os dois ângulos.
Semana 4: leitura da página de destino, revisão do registro e escolha das hipóteses do mês seguinte.

Dois testes por mês parecem pouco. Ao fim de um ano, são cerca de 24 respostas sobre a própria conta, registradas e comparáveis entre si.

O que muda na conversa com o cliente

Quando existe calendário, a reunião mensal mostra respostas, além das ações. O cliente vê o que foi testado, o que deu certo, o que deu errado e o que vem a seguir. O resultado ruim de um teste vira uma informação que evitou gasto maior, e a conversa sai do "por que não funcionou" para "o que testamos agora".

Na sua empresa, existe um calendário de testes com critério de corte definido antes, ou os testes acontecem conforme o mês pede?"""

INV = re.compile("[­᠎​-‏‪-‮⁠-⁯﻿]")
def limpa(t): return INV.sub("", t)

posts = [
 dict(data="2026-12-07", hora="08:00", formato="carrossel", tema="O clique da IA no Search Console", midia="csc_search-console-clique-da-ia.pdf", documentTitle="O clique da IA agora aparece no Search Console", texto=P1, primeiro_comentario=C1),
 dict(data="2026-12-08", hora="08:00", formato="estatico", tema="Black Friday: buscas por devolução +5.000%", midia="p_devolucao.png", documentTitle=None, texto=P2, primeiro_comentario=C2),
 dict(data="2026-12-09", hora="08:00", formato="video", tema="A peça escolhe o público (4 ângulos de criativo)", midia="p_criativo_motion.mp4", documentTitle=None, texto=P3, primeiro_comentario=""),
 dict(data="2026-12-10", hora="08:00", formato="estatico", tema="Ignite: janeiro se decide em dezembro (RAIO-X)", midia="p_janeiro.png", documentTitle=None, texto=P4, primeiro_comentario=""),
 dict(data="2026-12-11", hora="08:00", formato="carrossel", tema="Angiclin: +49% em marcações com R$1 mil", midia="cang_angiclin-49-marcacoes.pdf", documentTitle="Angiclin: +49% em marcações com R$ 1 mil por mês", texto=P5, primeiro_comentario=""),
]
for p in posts:
    for k in ("texto", "primeiro_comentario", "documentTitle", "tema"):
        if p.get(k): p[k] = limpa(p[k])
art = dict(data="2026-12-07", formato="artigo (publicação manual no LinkedIn)", titulo=ART_T, capa="art_capa.png", texto=limpa(ART))
json.dump(dict(semana="2026-12-07", posts=posts, artigo=art), open(HERE.parent / "agenda.json", "w"), ensure_ascii=False, indent=1)

ruim = re.compile("[—–]|[\U0001F300-\U0001FAFF☀-➿]|não é .*?, é |alavanc|potencializ|robust|jornada|desbloque|transformador|segredo|ninguém te conta")
for p in posts:
    print(p["data"], len(p["texto"]), "car.", ruim.findall(p["texto"]))
print("artigo", len(art["texto"].split()), "palavras", ruim.findall(art["texto"]))
