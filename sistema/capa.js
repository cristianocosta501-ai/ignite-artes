// Capa fixa dos Reels da Ignite. A estrutura não muda: assinatura, título, raio gigante e base laranja.
// Só o objeto na frente do raio troca, conforme o assunto. Carregue depois do engine.js.
// Uso, como primeira cena:  {html:capa({assunto:'anuncios',tema:'Meta Ads',titulo:'3 ajustes de',destaque:'5 minutos',selo:'Antes do Natal'})}
// Título: até 4 linhas (cerca de 8 palavras). O render.js reprova se passar disso.
// assunto: anuncios | busca | whatsapp | relatorio | raiox | ia | verba | alcance | tendencias
// Telas sempre simuladas, sem marca de terceiros. No grid do perfil aparece a faixa de y=240 a y=1680.
const _jan=(t,b)=>`<div class="br"><div class="bar"><i></i><i></i><i></i><span>${t}</span></div><div class="pn">${b}</div></div>`;
const _li=(n,v,c,off)=>`<div class="li"><i class="sw ${off?'on':''}"></i><span class="nm">${n}</span><b class="${c||''}">${v}</b></div>`;
const OBJETOS={
 anuncios:_jan('Gerenciador · ilustrativo',_li('Vídeo entrega','R$ 11')+_li('Carrossel','R$ 13')+_li('Foto vitrine','R$ 50','ruim',1)),
 busca:`<div class="busca"><svg viewBox="0 0 40 40"><circle cx="17" cy="17" r="12"/><path d="M26 26L37 37"/></svg><span>loja perto de mim</span></div><div class="br" style="margin-top:30px"><div class="pn"><div class="anu">Anúncio · ilustrativo</div><div class="anb">Sua loja, aberta agora</div><div class="anu">A 1,2 km · Retirada hoje</div></div></div>`,
 whatsapp:`<div class="nota">Conversa ilustrativa</div><div class="bubble">Quanto fica o serviço?</div><div class="bubble me">Segue o orçamento!</div><div class="bubble vz"><i></i><i></i><i></i></div>`,
 relatorio:_jan('Relatório de segunda · ilustrativo',`<div class="kp"><div class="k"><small>Vendas</small><b>84</b></div><div class="k"><small>Custo por venda</small><b><em>R$ 50</em></b></div></div><svg viewBox="0 0 760 170" style="width:100%;display:block;margin-top:20px"><path class="gr" d="M0 50H760M0 110H760"/><path class="ln" d="M14 150C150 140 210 110 330 100S560 60 746 16"/></svg>`),
 raiox:_jan('RAIO-X da conta · ilustrativo',`<div class="li"><u class="ok">✓</u><span class="nm">Pixel instalado</span></div><div class="li"><u class="no">×</u><span class="nm">Venda contada 2 vezes</span></div><div class="li"><u class="no">×</u><span class="nm">Verba em termo sem venda</span></div>`),
 ia:_jan('Assistente de IA · ilustrativo',`<div class="ped">Qual loja entrega até sexta e tem Pix?</div><div class="li" style="border:0;padding:22px 0 10px"><u class="ok">1</u><span class="nm">Loja com preço e prazo</span></div><div class="li" style="border:0;padding:10px 0"><u class="vz2">?</u><span class="nm" style="color:var(--apa)">Loja sem preço</span></div>`),
 verba:_jan('Conta da verba · ilustrativo',`<div class="li"><span class="nm">Vendas que você quer</span><b>10</b></div><div class="li"><span class="nm">Custo por venda</span><b>R$ 300</b></div><div class="li tot"><span class="nm">Verba do mês</span><b>R$ 3.000</b></div>`),
 alcance:_jan('Publicação · ilustrativo',`<div class="post"><i></i></div><div class="li" style="border:0;padding:22px 0 4px"><span class="nm">Enviado para amigos</span><b class="env">+ 18</b></div>`),
 tendencias:_jan('O que mudou · ilustrativo',`<div class="li"><u class="lj">1</u><span class="nm">Medição</span></div><div class="li"><u class="lj">2</u><span class="nm">Busca</span></div><div class="li"><u class="lj">3</u><span class="nm">Alcance</span></div>`)
};
function capa({assunto,tema,titulo,destaque='',selo=''}){
 if(!OBJETOS[assunto])throw new Error('capa: assunto desconhecido: '+assunto+'. Use '+Object.keys(OBJETOS).join(', '));
 return `<div class="capa"><div class="base"></div><div class="raio">${LOGO}</div><div class="ass"><span class="mrc">${LOGO}IGNITE</span><span class="ast">${tema}</span></div><h1 data-t>${titulo} <span class="hl">${destaque}</span></h1><div class="obj">${OBJETOS[assunto]}</div>${selo?`<div class="selo">${selo}</div>`:''}</div>`}
