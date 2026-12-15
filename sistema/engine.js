// Motor determinístico: tudo é função pura de t.
// Cortes padrão: 7 cenas em 30 s. Para cenas mais longas (demonstração), defina antes deste arquivo:
//   <script>window.CORTES=[0,5.4,12.9,20.4,27.4,32]</script>   (início de cada cena + fim do vídeo)
// Demonstração (tempos em segundos desde o início da cena):
//   <div class="cur" data-k="[[0,700,600],[1,300,200,1]]"></div>  cursor: [t,x,y,clique] dentro da .br
//   data-ty="0.6,1.8" digita o texto do elemento entre os dois tempos;  data-on="1.5" liga a classe .on nesse tempo
const W=1080,H=1920,CUTS=window.CORTES||[0,4.5,9,13.5,18,22.5,27,30],NC=CUTS.length-1;window.DURATION=CUTS[NC];window.FPS=30;
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));const eo=x=>1-Math.pow(1-clamp(x),3);const eio=x=>{x=clamp(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const LOGO=`<svg class="logo" xmlns="http://www.w3.org/2000/svg" viewBox="316 142 446 794"><path d="M456,920 C462,913 470,902 476,896 C481,889 488,881 490,878 C496,872 504,862 532,827 C540,817 547,808 547,808 C547,808 549,806 551,803 C553,800 566,785 579,768 C593,752 608,733 614,726 C620,718 625,712 625,712 C625,712 632,704 640,694 C647,685 663,666 674,652 C685,638 700,620 706,612 C713,603 720,594 722,592 C734,577 759,546 759,545 C759,544 740,544 668,544 C607,544 576,544 576,543 C576,542 580,538 585,532 C616,499 640,461 651,428 C661,396 662,390 662,360 C662,342 662,334 661,327 C659,317 655,301 652,292 C648,279 638,256 636,256 C635,256 635,259 635,264 C635,272 633,287 630,294 C626,307 614,328 612,325 C611,324 611,317 611,310 C611,251 588,194 547,152 C543,147 541,146 541,148 C541,149 541,157 542,167 C545,211 538,260 524,298 C518,311 508,331 501,342 C492,356 492,356 492,343 C492,328 491,318 487,305 C484,294 478,282 477,282 C476,282 471,294 465,308 C449,349 446,356 438,376 C433,387 427,402 424,411 C416,428 404,460 394,485 C390,494 382,513 376,528 C370,542 362,563 357,574 C353,586 346,604 342,614 C338,623 331,639 327,649 C323,659 320,667 320,668 C321,669 338,669 406,669 C456,669 492,669 492,670 C493,670 492,675 491,681 C488,696 484,718 474,770 C469,797 464,824 462,831 C461,838 460,845 460,846 C459,848 457,858 456,868 C454,878 451,892 450,898 C449,904 447,913 446,919 C444,929 444,935 446,932 C446,932 451,926 456,920Z"/></svg>`;
function clockHTML(h,label,sub){const a=(h%12)*30;let ticks='';for(let i=0;i<12;i++)ticks+=`<i style="transform:rotate(${i*30}deg) translateY(-126px)"></i>`;return `<div class="clock"><div class="face">${ticks}<b class="hh" style="transform:rotate(${a}deg)"></b><b class="mm"></b><b class="ss"></b></div><div class="clab">${label}</div><div class="csub">${sub}</div></div>`}
function words(el){const nodes=[...el.childNodes];el.innerHTML='';nodes.forEach(n=>{if(n.nodeType===3){n.textContent.split(/(\s+)/).forEach(w=>{if(!w)return;if(/^\s+$/.test(w)){el.appendChild(document.createTextNode(' '));return}const s=document.createElement('span');s.className='w';s.textContent=w;el.appendChild(s)})}else{const s=n;s.classList.add('w');el.appendChild(s)}})}
function init(scenes){window.__scenes=scenes;const root=document.getElementById('root');root.innerHTML=`<div id="bg"></div><div id="glow"></div>`+scenes.map((s,i)=>`<section id="s${i}" class="scene ${s.alt?'alt':''}" ${s.alt?'data-alt=1':''}>${s.html}</section>`).join('')+`<div id="bolt">${LOGO}</div><div id="flash"></div>`;
 scenes.forEach((s,i)=>{const e=document.getElementById('s'+i);e.querySelectorAll('[data-t]').forEach(words);s.el=e;s.words=[...e.querySelectorAll('.w')];s.seqs=[...e.querySelectorAll('[data-in]')];s.bars=[...e.querySelectorAll('[data-w]')];s.counts=[...e.querySelectorAll('[data-c]')];s.draw=[...e.querySelectorAll('[data-d]')];s.curs=[...e.querySelectorAll('.cur')];s.curs.forEach(c=>{c.innerHTML='<svg viewBox="0 0 29 35"><path d="M2 2V28L9 22L13.500 32.500L18.500 30.300L14 20.200H23.500Z" fill="#141518" stroke="#fff" stroke-width="2.500" stroke-linejoin="round"/></svg>';c.__k=JSON.parse(c.dataset.k)});s.tys=[...e.querySelectorAll('[data-ty]')];s.tys.forEach(c=>{c.__t=c.textContent});s.ons=[...e.querySelectorAll('[data-on]')];s.draw.forEach(p=>{const L=p.getTotalLength();p.style.strokeDasharray=L;p.dataset.len=L})});
 window.renderFrame=function(t){t=Math.min(t,CUTS[NC]-.001);let idx=scenes.length-1;for(let i=0;i<NC;i++)if(t>=CUTS[i]&&t<CUTS[i+1])idx=i;
  const pulse=.55+.25*Math.sin(t*Math.PI);document.getElementById('glow').style.opacity=pulse;document.getElementById('glow').style.transform=`translate(${Math.sin(t*.7)*80}px,${Math.cos(t*.5)*90}px) scale(${1+.08*Math.sin(t*1.3)})`;
  scenes.forEach((s,i)=>{const on=i===idx;s.el.style.display=on?'flex':'none';if(!on)return;const start=CUTS[i],end=CUTS[i+1],len=end-start;
   // A cena 1 já nasce pronta: o gancho está na tela no frame 0.
   const L=i===0?t-start+1.2:t-start;const exit=i<NC-1?clamp((t-(end-.3))/.3):0;
   s.el.style.opacity=1-exit;s.el.style.filter=exit?`blur(${exit*16}px)`:'none';s.el.style.transform=`scale(${1+exit*.06})`;
   const n=s.words.length,win=.72,st=n>1?Math.min(.075,(win)/(n-1)):0;s.words.forEach((w,k)=>{const p=eo((L-k*st)/.42);w.style.opacity=p;w.style.filter=p<1?`blur(${(1-p)*14}px)`:'none';w.style.transform=p<1?`translateY(${(1-p)*40}px)`:'none'});
   s.seqs.forEach(e=>{const d=+e.dataset.in;const p=eo((L-d)/.4);e.style.opacity=p;e.style.transform=p<1?`translateY(${(1-p)*50}px) scale(${.94+.06*p})`:'none'});
   s.bars.forEach(e=>{const d=+(e.dataset.in2||.2);e.style.width=(+e.dataset.w*eio((L-d)/(1.15-d)))+'%'});
   s.counts.forEach(e=>{const d=+(e.dataset.in2||.1);const v=Math.round(+e.dataset.c*eio((L-d)/(1.15-d)));e.textContent=v.toLocaleString('pt-BR')});
   s.draw.forEach(p=>{p.style.strokeDashoffset=p.dataset.len*(1-eio((L-.1)/1.05))});
   const T=t-start;
   s.curs.forEach(c=>{const k=c.__k;let a=k[0],b=k[0];for(let j=0;j<k.length;j++){if(T>=k[j][0]){a=k[j];b=k[j+1]||k[j]}}const p=b===a?1:eio((T-a[0])/Math.min(.5,b[0]-a[0]));c.style.transform=`translate(${a[1]+(b[1]-a[1])*p}px,${a[2]+(b[2]-a[2])*p}px)`;let cl=0;k.forEach(q=>{if(q[3]&&T>=q[0]&&T<q[0]+.45)cl=1-(T-q[0])/.45});c.style.setProperty('--cl',cl)});
   s.tys.forEach(c=>{const [a,b]=c.dataset.ty.split(',').map(Number);const n=Math.floor(c.__t.length*clamp((T-a)/(b-a))+1e-6);c.textContent=c.__t.slice(0,n)});
   s.ons.forEach(c=>c.classList.toggle('on',T>=+c.dataset.on));
   s.el.querySelectorAll('.ss').forEach(e=>e.style.transform=`rotate(${t*72}deg)`);s.el.querySelectorAll('.chip[data-f]').forEach((e,k)=>e.style.translate=`0 ${Math.sin(t*1.6+k)*9}px`);s.el.querySelectorAll('.ring').forEach(e=>e.style.transform=`rotate(${t*40}deg)`);
  });
  // raio + flash nos cortes
  let bo=0,bx=-400,fo=0;CUTS.slice(1,NC).forEach(c=>{const d=t-c;if(d>-.28&&d<.2){const p=(d+.28)/.48;bo=Math.sin(p*Math.PI);bx=-500+p*2080}if(Math.abs(d)<.1)fo=Math.max(fo,(1-Math.abs(d)/.1)*.55)});
  const b=document.getElementById('bolt');b.style.opacity=bo;b.style.transform=`translate(${bx}px,560px) rotate(14deg)`;document.getElementById('flash').style.opacity=fo;
 };
 window.textRects=()=>scenes.slice(0,NC-1).map((s,i)=>{const was=s.el.style.display;renderFrame(CUTS[i+1]-.5);const r=[...s.el.querySelectorAll('[data-t],[data-c],.txt')].filter(e=>!e.closest('[data-ph]')&&!e.closest('.clock .face')).map(e=>{const b=e.getBoundingClientRect();return [b.x,b.y,b.width,b.height].map(Math.round)});return r});
 window.CUTS_=CUTS;renderFrame(0);
}
