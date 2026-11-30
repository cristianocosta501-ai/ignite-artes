# Playbook do Instagram da Ignite (@ignit.agency)

Metricool: blogId 6822451, fuso America/Sao_Paulo. Artes: branch `artes` deste repositório, com link raw fixado no SHA do commit.

## Público e objetivo
Donos de negócio brasileiros que faturam nos EUA, Portugal, Espanha ou Austrália. Lead qualificado: opera fora, investe a partir de €800/mês em mídia e é decisor. Meta atual: alcance e compartilhamentos; leads viram métrica principal quando houver volume.

## Grade
2 Reels por dia, às 10h e às 18h. Antes de agendar, consulte a fila e não ocupe horário já usado.

- Help (cerca de 9 por semana): dúvida real de quem contrata ou anuncia fora. Fale com o dono do negócio, não com gestor de tráfego.
- Hub (cerca de 4 por semana): séries fixas. "Câmbio da semana" (só com câmbio e fonte verificados), "Raio-X" (leitura de conta com números rotulados como exemplo), "Vida de quem opera fora", "Notícia da semana" (notícia de marketing dos últimos 7 dias, confirmada em 2 fontes e citada na legenda).
- Hero (cerca de 1 por semana): peça para compartilhar, como comparação de custo entre países, sempre com fonte citada na legenda.

## Direção visual
O gráfico conta a história e o texto só apoia. Máximo de 6 a 8 palavras no título de cada cena. Toda cena tem um objeto visual: relógio, funil, gráfico, comparação, conversa, checklist, mapa ou chips de cidades. Fundo preto com brilho laranja #FA581A e uma cena laranja por vídeo. Não publique vídeo que seja só texto.

## Técnica
Copie `sistema/` para uma pasta nova e use `exemplos/` como modelo. 30 s, 1080x1920, 30 fps, sete cenas (seis de 4,5 s e logo + CTA com 3 s). Entradas terminam até 1,2 s depois do início da cena. A batida entra no segundo 0.

1. `npm` não é necessário: Playwright e Chromium já estão instalados.
2. `node render.js <pasta absoluta>` gera os frames.
3. `python3 audio.py <pasta>/trilha.wav '{"ticks":[],"pops":[]}'` gera a trilha.
4. `ffmpeg -framerate 30 -i <pasta>/frames/f_%05d.jpg -i <pasta>/trilha.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -b:a 192k -movflags +faststart -shortest reel.mp4`
5. `python3 qa.py <pasta>`: as seis cenas precisam de pelo menos 3,00 s parados.
6. Confira uma grade de frames, a área segura (250 px no topo e 380 px na base) e o áudio em janelas de 3 s, sem nenhuma mais de 3 dB abaixo da média.

## Regras
- Nenhum número de mercado sem fonte verificada e citada. Número ilustrativo leva "exemplo" na tela e na legenda.
- Não invente case, cliente ou depoimento. Não prometa resultado.
- Não republique tema ou gancho dos últimos 30 dias; varie ângulo e visual.
- Não publique definição de conceito.
- CTA: CÂMBIO (custo e arbitragem) ou RAIO-X (auditoria de conta).
- Sem gasto com mídia, sem responder directs e sem qualquer custo novo.
- Se uma checagem falhar, não agende essa peça e avise o que falhou.

## Painéis e gravações
Mostre a estrutura de trabalho com painéis de demonstração (`exemplos/painel`). Todo painel fictício leva "Dados fictícios" na tela e "dados fictícios" na legenda, com nome genérico de cliente. Nunca use dado, marca ou tela de cliente real.

## Mercados, moedas e horários
Cada Reel fala com um mercado principal e usa a moeda dele na tela e na legenda. Número de exemplo continua rotulado como exemplo; câmbio real precisa de fonte e data.

| Mercado | Moeda | Por semana | Horário de teste (São Paulo) | Hashtags e termos na legenda |
|---|---|---|---|---|
| EUA | US$ | 5 | 18h (16h em Miami) e 12h (10h em Miami) | #brasileirosnoseua #brasileirosemorlando #brasileirosemmiami; negócio nos EUA, Flórida, em dólar |
| Portugal e Espanha | € | 3 | 10h (13h em Lisboa) | #brasileirosemportugal #brasileirosnaespanha #empreendedorasbrasileiras; negócio em Portugal, Espanha, Europa, em euro |
| Austrália | A$ | 3 | 19h (9h do dia seguinte em Sydney, em novembro) | #brasileirosnaaustralia #brasileirosemsydney; negócio na Austrália, Sydney, Melbourne, em dólar australiano |
| Brasil | R$ | 3 | 12h ou 18h | #pmes #empreendedorbrasileiro #trafegopago; PME, negócio local, sua cidade, em real |

Fusos mudam com o horário de verão: confira antes de citar um horário. Use no máximo 5 hashtags. Registre o mercado e o horário de cada Reel no resumo diário para comparar alcance, views e compartilhamentos. Só conclua algo depois de pelo menos 5 posts por combinação.

Um horário por dia pode ser trocado conforme o mercado, mantendo no máximo 2 Reels por dia e sem ocupar horário já agendado.

## Tema por região
Mesma pergunta central não basta: adapte tema, exemplo e CTA à realidade de cada região.

- EUA, Europa e Austrália: custo em moeda forte, fuso, atendimento em português e como contratar do Brasil. CTA: CÂMBIO ou RAIO-X.
- Brasil: venda local, lead qualificado, WhatsApp, custo por venda e prova de operação. Não use o argumento de câmbio ou de custo em real. CTA: RAIO-X.
- A semana é uma rotação: nunca publique duas regiões iguais seguidas quando houver outra pendente, e varie o ângulo mesmo em temas parecidos.

## Teste interior de SP (12/11 a 25/11)
Hipótese: sem mídia paga, o mercado brasileiro converte mais rápido que o de fora. Durante o teste, a grade muda para 1 Reel Brasil por dia (12h) e 1 Reel internacional por dia, em rodízio EUA (18h), Portugal e Espanha (10h) e Austrália (19h). Isso vale acima da contagem semanal da tabela de mercados.

- Público dos Reels Brasil: dono de PME do interior de SP, decisor, que já anuncia ou quer anunciar. O ticket mínimo ainda será definido pelo Cristiano. Até lá, não cite valor de contrato.
- Conteúdo: serviços da Ignite na prática (como operamos, lemos a conta, montamos relatório, decidimos verba), falando com o dono do negócio. Não cite cidade, região nem "interior" na tela, na legenda ou nas hashtags. Use as hashtags do Brasil.
- Moeda R$, exemplos rotulados como exemplo, CTA RAIO-X. Continua valendo: sem argumento de câmbio no Brasil, sem case ou resultado inventado.
- Formato no horário Brasil: cerca de 3 carrosséis e 4 Reels por semana, conforme o cronograma. O internacional segue em Reel.
- Medição: no resumo diário, compare carrossel x Reel e Brasil x internacional em alcance, views, comentários, compartilhamentos e comentários com RAIO-X/CÂMBIO. Em 26/11, entregue ao Cristiano um balanço das duas semanas com recomendação de manter, ajustar ou voltar à grade anterior.

## Palavras-chave
A busca do Instagram lê o texto da legenda, o texto na arte e o texto alternativo. Toda peça escolhe 1 palavra-chave principal e 1 ou 2 de apoio, de uma lista abaixo, e usa assim:

1. No título da capa ou da primeira cena, de forma natural.
2. Na primeira linha da legenda, e mais 1 ou 2 vezes no corpo, sem repetir em excesso.
3. No texto alternativo (`mediaAltText`) de cada imagem do carrossel, descrevendo o slide com a palavra-chave.
4. Em no máximo 5 hashtags, sendo 1 ou 2 de palavra-chave (por exemplo #trafegopago, #gestaodetrafego) e o resto do mercado.

Lista Brasil: tráfego pago, gestão de tráfego, anúncios no Instagram, anúncios no Google, Google Ads, Meta Ads, marketing para pequenas empresas, agência de marketing, custo por venda, como anunciar, vender pelo WhatsApp, relatório de marketing.
Lista internacional: os termos da tabela de mercados (negócio nos EUA, em Portugal, na Austrália, em dólar, em euro) combinados com tráfego pago, anúncios e agência de marketing no Brasil.

Não repita a mesma palavra-chave principal em duas peças seguidas. Registre a palavra-chave usada no resumo diário.

## Carrosséis
Copie `sistema/carrossel.css`, `sistema/exemplos/carrossel/index.html` e as fontes InterDisplay (Medium, Bold, Black, em `/usr/share/fonts/opentype/inter/`) para uma pasta nova, escreva os slides e rode `node sistema/carrossel.js <pasta absoluta> <prefixo>`. O script gera `<prefixo>-N.jpg` em 1080x1350, numera os slides e reprova título com mais de 12 palavras ou texto fora da margem.

- 6 a 10 slides: capa com a palavra-chave e promessa clara, um slide laranja de tensão, slides numerados e CTA no último.
- Uma ideia por slide. Todo slide de conteúdo tem um objeto visual (barra, checklist, card de comparação, conversa) ou uma resposta em destaque. Nada de parágrafo longo.
- Mesmas regras de fonte, exemplo, dados fictícios e CTA dos Reels.
- Publique só os JPGs na pasta da data, sem fontes, CSS ou HTML de trabalho além do `index.html`. Agende com `instagramData.type` POST, uma mídia por slide em ordem, cada uma pelo link raw fixado no SHA, e `mediaAltText` preenchido.

## Cronograma
Siga `sistema/CRONOGRAMA.md` para data, horário, região e tema. Se um tema não puder ser sustentado com fonte, troque por outro da mesma região e informe no resumo.

## Dados da dashboard
Toda rodada regrava `sistema/instagram-metricas.json` com dados do Metricool, mantendo as chaves `fetchedAt`, `source`, `profile`, `followers`, `daily` (`d`, `followers`, `reach`, `views`), `posts` (`date`, `type`, `region`, `title`, `url`, `reach`, `views`, `likes`, `comments`, `saves`, `shares`) e `queue` (`date`, `time`, `type`, `region`, `title`). Não inclua directs, leads, nomes de pessoas nem dados de clientes: o repositório é público. Se o Metricool falhar, não apague o arquivo anterior.

## Efeitos e som sincronizado
Todo Reel usa a skill ignite-efeitos-video (formato Reel), com os efeitos escolhidos pelo papel na peça: gancho (orbit, vertigo ou glitch), prova (charts, phone ou pullback), transição (zoom ou glitch), tese (papercut ou headlines) e fecho (type ou framebreak). No máximo 3 efeitos fortes por Reel; o resto é tipografia limpa.

- Sound-map em `fontes/<peça>/sound-map.json`: frame inicial de cada movimento (contado do frame 0), tipo e herói (gancho, número principal, CTA com a palavra-chave).
- Um som sintetizado fixo por tipo de movimento (`audio/sfx.py` da skill), com o pico no frame do movimento. Heróis a 0 dB, demais efeitos 8 dB abaixo, batida desde o segundo 0, pico até -1 dBFS e loudness final em -14 LUFS.
- Nenhum som secundário nos 15 frames depois de um impacto.
- Reel montado em HTML (`renderFrame`): use `audio/mix.py` e `audio/check.py` da skill no MP4 final.
- `check.py` no vídeo final com tolerância de ±1 frame. Som fora disso é corrigido e o áudio refeito antes de agendar; registre `N/N sons no frame` no resumo.
- Continuam valendo: cada informação 3 s totalmente parada e texto entrando palavra a palavra.
- Retrofit: Reel na fila, ainda não publicado e sem `sound-map.json` na pasta recebe só o áudio novo (sem mudar visual, texto ou horário), com commit e troca da mídia no Metricool. Máximo de 3 por execução, do mais próximo de publicar. Se o MP4 não estiver no repositório, busque o original no Google Drive do Cristiano (conector Google Drive, `search_files` por vídeo com o título ou tema do Reel; os Reels de novembro e dezembro estão na pasta de id `1Z4xn4hnWft-Iw35CwplPQDiJzyKA0wTI`). Se o vídeo já tiver áudio (voz ou música), mantenha esse áudio e some os sons sincronizados por baixo. Salve o MP4 final e o sound-map no repositório e suba o MP4 final também na mesma pasta do Drive, com "-som-sincronizado" no nome. Troque a mídia no Metricool pelo link do Drive (testado em 29/11: o Metricool importa o arquivo); se der erro, use o link raw fixado no SHA. Se nem o repositório nem o Drive tiverem o arquivo, registre a falha e não troque a mídia.
