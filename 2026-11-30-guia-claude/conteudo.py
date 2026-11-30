"""Conteúdo do guia 'Claude no Marketing' (Ignit Agency). Colchetes = o que a pessoa preenche."""

CAPS = [
 ("01", "SETUP", "O CLAUDE NO SEU TIME", "Antes de pedir qualquer coisa, ensine o Claude sobre o seu negócio.", [
  ("Arquivo de contexto da marca", "Organize estas informações num documento de contexto da minha empresa: o que vendemos, para quem, ticket médio, diferenciais, concorrentes, tom de voz e palavras proibidas. Pergunte o que faltar antes de montar. Material: [cole site, bio, apresentação]."),
  ("Briefing que não volta", "Transforme este pedido solto num briefing com objetivo, público, mensagem principal, canal, formato, prazo e como vamos medir. Aponte tudo que ainda está vago. Pedido: [cole]."),
  ("Revisão sem dó", "Revise sua resposta anterior como um diretor de marketing exigente. Liste os 5 pontos mais fracos, o que ficou genérico e o que eu não conseguiria aplicar amanhã. Depois reescreva corrigindo."),
  ("Fluxo da semana", "Esta é minha rotina de marketing: [descreva]. Separe o que o Claude pode fazer sozinho, o que faz com minha revisão e o que só eu devo fazer. Monte o fluxo de segunda a sexta."),
 ]),
 ("02", "PESQUISA", "MERCADO E CLIENTE", "Descubra quem compra, por que compra e quem disputa a mesma verba.", [
  ("Tamanho da oportunidade", "Estime o mercado de [produto] em [cidade ou país] de baixo para cima: número de clientes possíveis x ticket x frequência de compra. Mostre cada premissa e marque as que eu preciso confirmar."),
  ("Voz do cliente", "Leia estas avaliações, comentários e mensagens de clientes: [cole]. Liste as 5 dores mais repetidas, as palavras exatas que eles usam e o que os fez comprar, por ordem de frequência."),
  ("Raio-x dos concorrentes", "Compare [minha marca] com [concorrente 1, 2 e 3] em oferta, preço, promessa principal, canais e prova social. Monte uma tabela e aponte o espaço que ninguém ocupa."),
  ("Oportunidades de 90 dias", "Cruzando o perfil de cliente e a análise de concorrentes acima, sugira 5 oportunidades de marketing para os próximos 90 dias, ordenadas por impacto e esforço."),
 ]),
 ("03", "POSICIONAMENTO", "O QUE VOCÊ FALA", "Mensagem clara vende antes do primeiro clique.", [
  ("Teste dos 5 segundos", "Esta é nossa frase de posicionamento: [cole]. Um cliente entende em 5 segundos o que vendemos, para quem e por que nós? Diga onde trava e proponha 3 versões mais claras."),
  ("Ângulos de mensagem", "Crie 10 ângulos de mensagem para [produto], cada um partindo de uma motivação diferente: economia, tempo, status, medo de errar, conveniência. Uma linha por ângulo."),
  ("Proposta de valor", "Monte a proposta de valor de [produto] no formato: para [público] que [problema], oferecemos [solução] que entrega [resultado], diferente de [alternativa]. Gere 3 opções."),
  ("Plano de teste de mensagem", "Escolha os 3 ângulos mais fortes da lista e monte um teste: hipótese, criativo de cada um, canal, verba mínima e a métrica que decide o vencedor."),
 ]),
 ("04", "PLANEJAMENTO", "TRIMESTRE E VERBA", "Plano com número, dono e data. O resto é intenção.", [
  ("Plano do trimestre", "Monte um plano de marketing para [trimestre] com a meta de [meta]. Divida por mês, com foco, ações, responsável e o indicador que mostra se o mês deu certo."),
  ("Divisão da verba", "Tenho [R$ por mês] para [canais]. Meu objetivo é [vendas ou leads] e meu histórico é este: [cole números]. Distribua a verba, justifique cada fatia e reserve uma parte para teste."),
  ("Canal certo agora", "Para um negócio de [segmento] com ticket de [R$] e ciclo de venda de [dias], quais 2 canais priorizar agora e quais deixar para depois? Explique pelo jeito que o cliente compra."),
  ("Agenda de testes", "Liste 6 testes para o trimestre, um por quinzena, com hipótese, o que muda, duração e critério de corte. Comece pelo que pode mexer mais no custo por resultado."),
 ]),
 ("05", "CONTEÚDO", "PAUTA QUE SAI", "Pilares, pautas e calendário sem página em branco.", [
  ("Pilares de conteúdo", "Crie 4 pilares de conteúdo para [marca], com o papel de cada um no funil e a proporção por semana. Público: [descreva quem você quer atrair]."),
  ("De tema a pauta", "Transforme estes temas soltos em pautas com gancho, ideia central, formato (reel, carrossel ou estático) e chamada para ação: [cole temas]."),
  ("Plano de produção", "Para estas 5 pautas [cole], monte o plano de produção da semana: o que gravar, o que desenhar, quem aprova e o dia de publicar cada uma."),
  ("Calendário de 30 dias", "Monte um calendário de 30 dias para Instagram, TikTok e LinkedIn, com [frequência] posts por semana, incluindo as datas comerciais de [mês] que fazem sentido para [segmento]."),
 ]),
 ("06", "VÍDEO", "VÍDEO CURTO E UGC", "Os 3 primeiros segundos decidem o resto.", [
  ("Banco de ganchos", "Escreva 15 ganchos de até 3 segundos para um vídeo sobre [tema]. Varie o tipo: pergunta, número, contradição, cena do dia a dia e erro comum."),
  ("Roteiro de 30 segundos", "Roteiro de 30 segundos para [produto]: gancho, problema, demonstração, prova e chamada. Para cada trecho, a fala e o que aparece na tela."),
  ("Conceitos de UGC", "Crie 5 conceitos de vídeo UGC para [produto], cada um com o perfil de quem grava, o cenário, a fala principal e a objeção que o vídeo derruba."),
  ("Revisão de vídeo", "Esta é a transcrição do meu vídeo: [cole]. Aponte em que segundo a pessoa vai rolar a tela, o que cortar e como deixar o gancho mais forte."),
 ]),
 ("07", "CREATORS", "CREATORS E INFLUENCERS", "Escolha pelo público dele, não pelo número de seguidores.", [
  ("Perfil do creator ideal", "Defina o creator ideal para [marca]: tamanho, nicho, tom, perfil do público e sinais de alerta. Depois transforme isso numa ficha de avaliação com notas de 1 a 5."),
  ("Primeiro contato", "Escreva uma mensagem curta de primeiro contato para [creator], mostrando que conheço o trabalho dele e dizendo o que proponho, sem cara de disparo em massa."),
  ("Brief do creator", "Monte o brief para creators: objetivo, mensagem obrigatória, o que é livre, o que é proibido, formato, prazo, direito de uso de imagem e como vamos medir."),
  ("Nota do conteúdo", "Avalie este conteúdo de creator contra o brief: [cole roteiro ou transcrição]. Dê nota de 1 a 10 para gancho, clareza, marca e chamada, com os ajustes de cada um."),
 ]),
 ("08", "ANÚNCIOS", "CRIATIVO E TESTE", "Na mídia paga, o criativo é a nova segmentação.", [
  ("Insight vira anúncio", "Transforme estes insights de cliente em 5 conceitos de anúncio para [Meta, TikTok ou Google], cada um com ângulo, visual, texto principal e chamada: [cole insights]."),
  ("Variações de copy", "Escreva 5 textos principais, 5 títulos e 3 descrições para este anúncio, dentro do limite de caracteres de [plataforma] e sem promessa que a política de anúncios reprove: [cole]."),
  ("Checagem de fadiga", "Analise estes dados por criativo: [cole data, impressões, frequência, CTR e CPA]. Diga quais estão em fadiga, desde quando e o que colocar no lugar."),
  ("Teste de criativos", "Monte um teste de criativos para [campanha] com [R$ por dia]: quantos anúncios, estrutura de campanha, duração e regra para declarar o vencedor."),
 ]),
 ("09", "E-MAIL", "E-MAIL E RECOMPRA", "Quem já comprou é o cliente mais barato que existe.", [
  ("Jornada do cliente", "Desenhe a jornada de e-mail e WhatsApp de [negócio]: boas-vindas, carrinho abandonado, pós-compra, recompra e reativação, com gatilho e objetivo de cada etapa."),
  ("Sequência de boas-vindas", "Escreva 3 e-mails de boas-vindas para [público], com assunto, pré-cabeçalho, corpo curto e uma única chamada para ação em cada um."),
  ("Teste A/B de e-mail", "Monte um plano de teste A/B para meus e-mails: o que testar primeiro, tamanho mínimo da base para o teste valer e como ler o resultado."),
  ("Conserto da sequência", "Esta é minha sequência atual, com taxas de abertura e clique: [cole]. Diga em qual e-mail ela perde gente e reescreva o mais fraco."),
 ]),
 ("10", "LANÇAMENTOS", "LANÇAMENTO NA RUA", "Uma mensagem central, repetida em todas as peças.", [
  ("Plano de lançamento", "Monte o plano de lançamento de [produto] com público, oferta, canais, fases (aquecimento, abertura, último dia) e a meta de cada fase."),
  ("Mensagem e peças", "Liste todas as peças do lançamento (posts, anúncios, e-mails, página e mensagens de WhatsApp) e escreva a mensagem central que todas devem repetir."),
  ("Cronograma dia a dia", "Transforme o plano em cronograma dia a dia de [número] semanas, com responsável e prazo de aprovação de cada peça."),
  ("Revisão pós-lançamento", "Com estes números do lançamento [cole], compare com a meta, aponte o que funcionou e o que falhou, e proponha 3 decisões para o próximo."),
 ]),
 ("11", "RELATÓRIOS", "NÚMERO QUE DECIDE", "Relatório bom termina numa decisão, não num gráfico.", [
  ("Métricas que importam", "Para o objetivo de [vendas, leads ou marca], defina a métrica principal, 3 métricas de apoio e quais eu devo parar de olhar. Uma linha de explicação para cada."),
  ("Relatório do mês", "Monte o relatório do mês com estes dados: [cole]. Resumo em 3 frases, números contra a meta, o que mudou em relação ao mês anterior e próximos passos."),
  ("Resultado por canal", "Quebre os resultados por canal: [cole Meta, Google, TikTok e orgânico]. Compare custo por resultado, participação na receita e tendência das últimas 4 semanas."),
  ("Resumo para o dono", "Escreva o resumo semanal para o cliente em até 8 linhas, na língua de quem é dono do negócio e sem jargão: o que aconteceu, por quê e o que vamos fazer."),
 ]),
 ("12", "TIME", "TIME RODANDO COM IA", "O Claude organiza. A decisão continua sendo sua.", [
  ("Meta vira tarefa", "Transforme a meta [ex.: 200 leads no mês] em tarefas claras para cada pessoa do time [nomes e funções], com entrega e prazo."),
  ("Feedback que ajuda", "Revise este trabalho [cole] e escreva um feedback direto: o que manter, o que mudar e por quê, no tom de quem quer ver a pessoa evoluir."),
  ("Reunião de 30 minutos", "Monte a pauta de uma reunião semanal de marketing de 30 minutos: números da semana, bloqueios, decisões e prioridades da próxima."),
  ("Lista de prioridades", "Organize esta lista de pedidos por impacto e esforço: [cole]. Diga o que fazer esta semana, o que adiar e o que cortar."),
 ]),
]
