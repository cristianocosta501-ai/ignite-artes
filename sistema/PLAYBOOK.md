# Playbook do Instagram da Ignite (@ignit.agency)

Direção em vigor desde 14/12/2026, definida pelo Cristiano: 5 peças por semana, público Brasil, layout claro com laranja. A direção anterior (2 posts por dia, rodízio internacional, fundo preto) está no histórico do git e não vale mais.

Metricool: blogId 6822451, fuso America/Sao_Paulo. Artes: branch `artes` deste repositório, com link raw fixado no SHA do commit.

## Público e objetivo
Donos de pequenas e médias empresas no Brasil, decisores, que já anunciam ou querem anunciar. Fale com o dono do negócio, não com o gestor de tráfego. Não cite outros países nem câmbio. Se a peça falar de quem é a Ignite, a formulação é "no Brasil e no exterior".

Meta: alcance, compartilhamentos e retenção dos Reels. O fluxo diminuiu porque o rendimento estava baixo; a prioridade é cada peça render mais, não publicar mais.

## Grade
5 peças por semana, de segunda a sexta, 1 por dia, às 12h. Só Reels e carrosséis, sem estático de imagem única. Referência: 3 Reels e 2 carrosséis, alternados. Semana com feriado pode ter menos peças. Sábado e domingo ficam sem post no Instagram.

Antes de produzir, consulte a fila do Metricool:
- Se o dia já tem peça na fila, não produza outra, mesmo que o cronograma diga outra coisa. As peças que o Cristiano agenda contam na grade.
- Nunca passe de 1 peça por dia nem de 5 por semana.

Três pilares, distribuídos ao longo da semana:
- Tendências de marketing: novidade das plataformas, da busca, da IA ou do consumo, com fonte, traduzida em decisão para o dono.
- Dicas de otimização: ajuste prático de conta, página, atendimento ou perfil que a pessoa consegue aplicar no mesmo dia.
- Serviços e melhorias da Ignite: como a gente trabalha (RAIO-X, painel, relatório de segunda, criativo, página).

Toda peça tem introdução, explicação e conclusão, e mostra o porquê das coisas.

## Direção visual
Layout claro com laranja, na linguagem da skill criativos-estilo-criador. As referências são as peças de 15/12 a 30/12: `2026-12-15/reel-3-ajustes-meta-ads.mp4`, `2026-12-17/reel-raio-x.mp4` e `2026-12-21/reel-orcamento-sumiu.mp4`.

- Fundo off-white #F3F2EF com grade de pontos leve, texto grafite #141518 e laranja chapado em blocos, adesivos e palavras de destaque. No Instagram o laranja é o vivo, #FB5817 (aprovado pelo Cristiano em 15/12/2026); o perfil de marca em `sistema/marcas/ignite.json` (branch main) segue com #D9480F para os outros usos. Não use fundo preto, brilho laranja nem degradê.
- Título gigante em maiúsculas, com uma parte em laranja. Adesivos e etiquetas levemente girados, com sombra. Pílula manuscrita quando ajudar.
- Capa fixa em todo Reel (`sistema/capa.js`, definida em 15/12/2026): assinatura da Ignite com o tema, título, raio gigante e base laranja são sempre iguais; só o objeto na frente do raio muda com o assunto (`anuncios`, `busca`, `whatsapp`, `relatorio`, `raiox`, `ia`, `verba`, `alcance`, `tendencias`). É a primeira cena do Reel e já nasce pronta no frame 0, então qualquer ponto dela serve como capa no Metricool. Assunto sem objeto: crie um novo em `OBJETOS`, no mesmo estilo, sem marca de terceiros.
- Reel que não começa com a capa fixa (os que o Cristiano agenda prontos): gere a imagem com `node sistema/capa-jpg.js` e use o link raw em `videoThumbnailUrl`. Ao atualizar um post na fila, mantenha o `videoThumbnailUrl` que ele já tem; sem isso a capa se perde. Os Reels de 17 a 30/12 já usam essas imagens (`<data>/capa-*.jpg`).
- Reel mostra demonstração: tela simulada em uso (gerenciador de anúncios, WhatsApp, planilha, relatório), com cursor, clique e digitação, e imagens. Nunca só texto e gráfico simples.
- Tela simulada leva "ilustrativo" na arte e na legenda, sem logo nem marca de terceiros.
- Carrossel visual: imagem, mapa, gráfico ou exemplo de produto em cada slide, não só cartão com texto.
- Título sem nada por cima, nada cortado, área segura respeitada.

Os modelos já estão nesse layout (convertidos em 15/12/2026). As cores ficam em `:root` no topo de `sistema/style.css` e `sistema/carrossel.css`: `--lar` (#FB5817) para blocos e títulos grandes, `--lat` (#B53A0B) para texto laranja menor, por legibilidade. Componentes prontos: `.selo` (adesivo; variações `.k` preta, `.w` branca, `.dir` à direita), `.pil` (pílula em itálico), `.tema` (chip do assunto), `.br` (janela simulada), `.li` + `.sw` (lista com chave), `.campo` (texto digitado) e `.cur` (cursor com clique). Use `<span class="nb">` em termos que não podem quebrar de linha, como RAIO-X.

## Técnica
Copie `sistema/` para uma pasta nova e use `exemplos/` como modelo. De 30 a 33 s, 1080x1920, 30 fps. Modelo padrão do sistema: sete cenas (seis de 4,5 s e logo + CTA com 3 s). Para Reel de demonstração (o preferido), parta de `exemplos/demonstracao`: gancho, três passos de cerca de 7 s e CTA. Os tempos ficam em `window.CORTES` no `index.html`, e `render.js` e `qa.py` seguem essa lista sozinhos. Os comandos de cursor, digitação e chave estão comentados no topo do `engine.js`. Com duração diferente de 30 s, a trilha vem do `mix.py` da skill de efeitos, porque `audio.py` só gera 30 s. Entradas terminam até 1,2 s depois do início da cena. A batida entra no segundo 0.

1. `npm` não é necessário: Playwright e Chromium já estão instalados.
2. `node render.js <pasta absoluta>` gera os frames.
3. `python3 audio.py <pasta>/trilha.wav '{"ticks":[],"pops":[]}'` gera a trilha.
4. `ffmpeg -framerate 30 -i <pasta>/frames/f_%05d.jpg -i <pasta>/trilha.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -b:a 192k -movflags +faststart -shortest reel.mp4`
5. `python3 qa.py <pasta>`: todas as cenas de conteúdo precisam de pelo menos 3,00 s parados.
6. Confira uma grade de frames, a área segura (250 px no topo e 380 px na base) e o áudio em janelas de 3 s, sem nenhuma mais de 3 dB abaixo da média.

## Regras
- Nenhum número de mercado sem fonte verificada e citada. Número ilustrativo leva "exemplo" na tela e na legenda.
- Não invente case, cliente ou depoimento. Não prometa resultado.
- Não republique tema ou gancho dos últimos 30 dias; varie ângulo e visual.
- Não publique definição de conceito.
- CTA: RAIO-X nas peças de serviço (diagnóstico gratuito da conta, em relatório, entregue em até 7 dias). Nas outras, um pedido simples: mandar para alguém, salvar ou comentar. CÂMBIO saiu de uso.
- Sem gasto com mídia, sem responder directs e sem qualquer custo novo.
- Se uma checagem falhar, não agende essa peça e avise o que falhou.

## Painéis e gravações
Mostre a estrutura de trabalho com painéis de demonstração (`exemplos/painel`). Todo painel fictício leva "Dados fictícios" na tela e "dados fictícios" na legenda, com nome genérico de cliente. Nunca use dado, marca ou tela de cliente real.

## Moeda e hashtags
Moeda R$, com número de exemplo rotulado. No máximo 5 hashtags: #trafegopago, #pmes, #empreendedorbrasileiro, #marketingdigital ou as da palavra-chave.

## O que os dados mostram
- Reel com dor direta do dono alcança mais: "Por que meu anúncio parou de vender do nada?" teve 145 de alcance e 3 compartilhamentos (23/11).
- Postando até 3 vezes por dia, o alcance diário caiu. Por isso a grade de 5 por semana.
- O balanço do teste de novembro está em `sistema/balanco-teste-interior.md`.
- Compare Reel x carrossel e os três pilares em alcance, views, compartilhamentos e taxa de visualização. Só conclua algo com pelo menos 5 peças por combinação.

## Palavras-chave
A busca do Instagram lê o texto da legenda, o texto na arte e o texto alternativo. Toda peça escolhe 1 palavra-chave principal e 1 ou 2 de apoio, de uma lista abaixo, e usa assim:

1. No título da capa ou da primeira cena, de forma natural.
2. Na primeira linha da legenda, e mais 1 ou 2 vezes no corpo, sem repetir em excesso.
3. No texto alternativo (`mediaAltText`) de cada imagem do carrossel, descrevendo o slide com a palavra-chave.
4. Em no máximo 5 hashtags, sendo 1 ou 2 de palavra-chave (por exemplo #trafegopago, #gestaodetrafego) e o resto do público.

Lista: tráfego pago, gestão de tráfego, anúncios no Instagram, anúncios no Google, Google Ads, Meta Ads, marketing para pequenas empresas, agência de marketing, custo por venda, como anunciar, vender pelo WhatsApp, relatório de marketing.

Não repita a mesma palavra-chave principal em duas peças seguidas. Registre a palavra-chave usada no resumo diário.

## Carrosséis
Copie `sistema/carrossel.css`, `sistema/exemplos/carrossel/index.html` e as fontes InterDisplay (Medium, Bold, Black, em `/usr/share/fonts/opentype/inter/`) para uma pasta nova, escreva os slides e rode `node sistema/carrossel.js <pasta absoluta> <prefixo>`. O script gera `<prefixo>-N.jpg` em 1080x1350, numera os slides e reprova título com mais de 12 palavras ou texto fora da margem.

- 6 a 10 slides: capa com a palavra-chave e promessa clara, um slide laranja chapado de tensão, slides numerados e CTA no último.
- Uma ideia por slide. Todo slide de conteúdo tem um objeto visual (barra, checklist, card de comparação, conversa) ou uma resposta em destaque. Nada de parágrafo longo.
- Mesmas regras de fonte, exemplo, dados fictícios e CTA dos Reels.
- Publique só os JPGs na pasta da data, sem fontes, CSS ou HTML de trabalho além do `index.html`. Agende com `instagramData.type` POST, uma mídia por slide em ordem, cada uma pelo link raw fixado no SHA, e `mediaAltText` preenchido.

## Cronograma
Siga `sistema/CRONOGRAMA.md` para data, horário, pilar e tema. A fila do Metricool vale mais que o cronograma. Se um tema não puder ser sustentado com fonte, troque por outro do mesmo pilar e informe no resumo.

## Dados da dashboard
Toda rodada regrava `sistema/instagram-metricas.json` com dados do Metricool, mantendo as chaves `fetchedAt`, `source`, `profile`, `followers`, `daily` (`d`, `followers`, `reach`, `views`), `posts` (`date`, `type`, `region`, `title`, `url`, `reach`, `views`, `likes`, `comments`, `saves`, `shares`) e `queue` (`date`, `time`, `type`, `region`, `title`). Use `region` "Brasil" nas peças novas. Não inclua directs, leads, nomes de pessoas nem dados de clientes: o repositório é público. Se o Metricool falhar, não apague o arquivo anterior.

## Efeitos e som sincronizado
Todo Reel usa a skill ignite-efeitos-video (formato Reel), com os efeitos escolhidos pelo papel na peça: gancho (orbit, vertigo ou glitch), prova (charts, phone ou pullback), transição (zoom ou glitch), tese (papercut ou headlines) e fecho (type ou framebreak). No máximo 3 efeitos fortes por Reel; o resto é tipografia limpa.

- Sound-map em `fontes/<peça>/sound-map.json`: frame inicial de cada movimento (contado do frame 0), tipo e herói (gancho, número principal, CTA com a palavra-chave).
- Um som sintetizado fixo por tipo de movimento (`audio/sfx.py` da skill), com o pico no frame do movimento. Heróis a 0 dB, demais efeitos 8 dB abaixo, batida desde o segundo 0, pico até -1 dBFS e loudness final em -14 LUFS.
- Nenhum som secundário nos 15 frames depois de um impacto.
- Reel montado em HTML (`renderFrame`): use `audio/mix.py` e `audio/check.py` da skill no MP4 final.
- `check.py` no vídeo final com tolerância de ±1 frame. Som fora disso é corrigido e o áudio refeito antes de agendar; registre `N/N sons no frame` no resumo.
- Continuam valendo: cada informação 3 s totalmente parada e texto entrando palavra a palavra.
- Retrofit: Reel na fila, ainda não publicado e sem `sound-map.json` na pasta recebe só o áudio novo (sem mudar visual, texto ou horário), com commit e troca da mídia no Metricool. Máximo de 3 por execução, do mais próximo de publicar. Se o MP4 não estiver no repositório, busque o original no Google Drive do Cristiano (conector Google Drive, `search_files` por vídeo com o título ou tema do Reel; os Reels até 06/12 estão na pasta de id `1Z4xn4hnWft-Iw35CwplPQDiJzyKA0wTI`; os de 15/12 em diante, nas pastas `1AN35x1cDhqj677WhFzRykfjMoAFaL0Hd` e `17wHUJUC4d0lMRkvozkykKaGVwwBrIWKm`). Se o vídeo já tiver áudio (voz ou música), mantenha esse áudio e some os sons sincronizados por baixo. Salve o MP4 final e o sound-map no repositório e suba o MP4 final também na pasta `1Z4xn4hnWft-Iw35CwplPQDiJzyKA0wTI` do Drive, com "-som-sincronizado" no nome. Troque a mídia no Metricool pelo link do Drive (testado em 29/11: o Metricool importa o arquivo); se der erro, use o link raw fixado no SHA. Se nem o repositório nem o Drive tiverem o arquivo, registre a falha e não troque a mídia.
