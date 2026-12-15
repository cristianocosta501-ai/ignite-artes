// Gera a capa fixa como imagem, para usar em videoThumbnailUrl no Metricool.
// node sistema/capa-jpg.js <saida.jpg> '{"assunto":"verba","tema":"Planejamento","titulo":"A verba de janeiro","destaque":"em 3 contas","selo":"Salva esse"}'
// Opcional: "troca":["texto do objeto","texto novo"]
const {chromium}=require('playwright'),fs=require('fs'),os=require('os'),path=require('path');(async()=>{const out=path.resolve(process.argv[2]),c=JSON.parse(process.argv[3]);const d=fs.mkdtempSync(os.tmpdir()+'/capa-');
for(const f of ['style.css','engine.js','capa.js'])fs.copyFileSync(path.join(__dirname,f),d+'/'+f);for(const f of ['Medium','Bold','Black'])fs.copyFileSync(`/usr/share/fonts/opentype/inter/InterDisplay-${f}.otf`,`${d}/InterDisplay-${f}.otf`);
fs.writeFileSync(d+'/index.html','<!doctype html><meta charset=utf-8><link rel=stylesheet href=style.css><div id=root></div><script src=engine.js></script><script src=capa.js></script>');
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.log('ERR',e.message);process.exitCode=1});await p.goto('file://'+d+'/index.html');
const alt=await p.evaluate(async c=>{if(c.troca){if(!OBJETOS[c.assunto].includes(c.troca[0]))throw new Error('troca: texto não encontrado');OBJETOS[c.assunto]=OBJETOS[c.assunto].replace(...c.troca)}init(Array.from({length:7},()=>({html:capa(c)})));await document.fonts.ready;renderFrame(0);return Math.round(document.querySelector('.capa h1').getBoundingClientRect().bottom)},c);
if(alt>880){console.log('FALHA título passa do limite',alt);process.exitCode=1}else{await p.screenshot({path:out,type:'jpeg',quality:93});console.log('ok',out,alt)}await b.close();fs.rmSync(d,{recursive:true})})()
