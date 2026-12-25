const f=s=>(s||'').replace(/"([^"]+)"/g,'“$1”').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/\*(.+?)\*/g,'<em>$1</em>');
const ps=s=>s?'<div class="b">'+f(s).split('\n\n').map(x=>'<p>'+x.replace(/\n/g,'<br>')+'</p>').join('')+'</div>':'';
const PH={a:['amanda-a.jpg','1210px','50% 0'],a2:['amanda-a.jpg','1500px','49% 6%'],b:['amanda-b.jpg','1370px','48% 0']};
const ph=(k,z)=>{const[p,w,o]=PH[k];return `<div class="ph" style="background-image:url(${p});background-size:${z||w} auto;background-position:${o}"></div>`};
const sg=(a='<i>→</i>')=>`<div class="sg"><span>@amandarecria</span>${a}</div>`;
const fade=(a,b)=>`<div class="ov" style="background:linear-gradient(180deg,rgba(23,17,11,0) ${a}%,rgba(23,17,11,.88) ${b}%,#17110B 100%)"></div>`;
window.card=(p,i)=>{const s=p.slides[i],h=`<div class="h">${f(s.h)}</div>`,last=i===p.slides.length-1,g=sg(last?'':undefined),bg=s.bg||'dark';
const c=(cls,x)=>`<div class="c ${cls}">${x}</div>`,w=x=>`<div class="w">${x}</div>`;
switch(s.t){
case'frase':return c('fra '+bg,w(h+ps(s.b))+g);
case'msgs':return c(bg,w(h+'<div class="ms">'+s.l.map(x=>`<div><b>${x[0]}</b><span>${x[1]}</span></div>`).join('')+'</div>')+g);
case'ano':{const fw=(x,y,r,n,k)=>Array.from({length:n},(_,i)=>{const a=i/n*6.283,q=i%2?.72:1;return `<path d="M${x+Math.cos(a)*r*.22} ${y+Math.sin(a)*r*.22}L${x+Math.cos(a)*r*q} ${y+Math.sin(a)*r*q}" stroke="${k}" stroke-width="7" stroke-linecap="round"/><circle cx="${x+Math.cos(a)*r*(q+.12)}" cy="${y+Math.sin(a)*r*(q+.12)}" r="6" fill="${k}"/>`}).join('');
return c('ano',`<svg viewBox="0 0 1080 1350">${fw(540,300,215,28,'#E4C988')}${fw(195,215,120,18,'#C2417A')}${fw(890,200,130,20,'#F6E3BC')}${fw(150,560,80,14,'#E4C988')}${fw(930,540,90,14,'#C2417A')}</svg>`+`<div class="w"><div class="y">2027</div>${h}</div>`+g)}
case'check':return c(bg,w(h+'<div class="ck">'+s.l.map(x=>`<p><i></i><span>${x}</span></p>`).join('')+'</div>'+ps(s.b))+g);
case'fill':return c('fil '+bg,w(h+'<div class="ln"></div><div class="ln"></div>'+ps(s.b))+g);
case'prod':return c('prd '+bg,w(h+`<div class="bk"><img src="logo.png"><div><small>${s.tag}</small><strong>${f(s.nome)}</strong></div><span>Agência Recria</span></div><div class="pill">${s.b}</div>`)+g);
case'swap':{const L=[['Em vez de','Experimente'],['Antes','Depois'],['O conselho','O que eu digo']][s.r||0];return c('sw '+bg,w(`<div class="x"><div class="lb">${L[0]}</div><p>${f(s.a)}</p></div><div class="o"><div class="lb">${L[1]}</div><p>${f(s.z)}</p></div>`)+g)}
case'est':return c('es '+bg,w(h+ps(s.b)+`<div class="f">${s.s}</div><div class="u"><b>Na prática:</b> ${s.u}</div>`)+g);
case'vs':return c('vs',`<div class="hh">${s.h}</div><div class="a"><b>${s.a[0]}</b><span>${s.a[1]}</span></div><div class="z"><b>${s.z[0]}</b><span>${s.z[1]}</span></div><div class="ou">ou</div>`+g);
case'proib':return c('pr2 '+bg,w(h+ps(s.b)+'<div class="k">'+s.l.map(x=>`<span>${x}</span>`).join('')+'</div>')+g);
case'cam':{const q=(k,x)=>`<div class="p ${k}"><b>${x[0]}</b>${x[1].map(y=>`<span>${y}</span>`).join('')}</div>`;return c('cam',`<div class="hh">${h}</div>${q('p1',s.a)}${q('p2',s.z)}<div class="ft"><span>@amandarecria</span><div class="pill">${s.b}</div></div>`)}
case'natal':{const ramo=(x,y,r,sx)=>{let o='';for(let i=0;i<13;i++){const t=i*27,l=78-i*3.6;for(const d of[-1,1])o+=`<path d="M${t} 0Q${t+l*.45} ${d*l*.35} ${t+l*.75} ${d*l*.8}" stroke="${i%2?'#7FA07A':'#5F8566'}" stroke-width="9" stroke-linecap="round" fill="none"/>`}return `<g transform="translate(${x} ${y}) scale(${sx} 1) rotate(${r})"><path d="M0 0H350" stroke="#8B6A3E" stroke-width="8" stroke-linecap="round"/>${o}</g>`};
const b=(x,y,r)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="#C9304B"/><circle cx="${x-r*.35}" cy="${y-r*.35}" r="${r*.22}" fill="#fff" opacity=".7"/>`;
return c('nat',`<div class="ar">${ph('b','900px')}</div><svg viewBox="0 0 1080 1350">${ramo(540,778,-6,1)}${ramo(540,778,-6,-1)}${b(505,778,27)}${b(566,770,31)}${b(540,812,25)}${[[90,150],[150,420],[960,210],[990,520],[80,640],[925,70],[1000,760],[60,300]].map(p=>`<path d="M${p[0]} ${p[1]-17}L${p[0]+4} ${p[1]-4}L${p[0]+17} ${p[1]}L${p[0]+4} ${p[1]+4}L${p[0]} ${p[1]+17}L${p[0]-4} ${p[1]+4}L${p[0]-17} ${p[1]}L${p[0]-4} ${p[1]-4}Z" fill="#E4C988"/>`).join('')}</svg><div class="tx"><div class="t1">${f(s.s).replace(/\n/g,"<br>")}</div><div class="t2">Feliz Natal</div></div>`+sg(''))}
case'foto':return c('nx',ph('b'));
case'capa':return c('capa',ph(s.f)+fade(46,76)+w(h+`<div class="s">${f(s.s)}</div>`)+g);
case'cta':return s.f?c('ctaf capa',ph(s.f)+fade(40,66)+w(h+ps(s.b)+`<div class="pill">${s.p}</div>`)+g):c(bg,w(h+ps(s.b)+`<div class="pill">${s.p}</div>`)+g);
case'txt':return c(bg+(s.big?' big':'')+(s.cover?' cov':''),w(h+ps(s.b))+g);
case'num':return c(bg+' num'+(s.cover?' m':''),w(`<div><div class="n">${s.n}</div><div class="u">${s.u}</div></div>`+ps(s.b))+g);
case'step':return c(bg+' step',w(`<div class="n">${s.n}</div>`+h+ps(s.b))+g);
case'list':{const o=s.l.every(x=>/^\d$/.test(x[0]));return c(bg,w(h+`<div class="l${o?' o':''}">`+s.l.map(x=>`<div><b>${x[0]}</b><span>${x[1]}</span></div>`).join('')+'</div>'+ps(s.b))+g)}
case'bars':return c(bg,w(h+'<div class="br">'+[['Mês 1',300],['Mês 2',400],['Mês 3',500]].map(x=>`<div style="height:${x[1]/5}%"><b>R$ ${x[1]}<br>mil</b><span>${x[0]}</span></div>`).join('')+'</div>')+g);
case'rtxt':return c('r '+bg,w(h+`<div class="s">${f(s.s)}</div>`)+g);
case'rfoto':return c('r rf',ph(s.f,s.f==='a'?'1640px':'1500px')+fade(42,72)+w(h)+g);
case'rcal':return c('r q cream',w(h+'<div class="cal"><b>dezembro</b><span>29</span><small>faltam 3 dias</small></div>')+g);
case'rpasta':return c('r q cream',w(h+'<div class="fo"><svg viewBox="0 0 760 520"><path d="M30 90q0-40 40-40h200l60 60h360q40 0 40 40v320q0 40-40 40H70q-40 0-40-40z" fill="#A97F2C"/><path d="M30 190h700v280q0 40-40 40H70q-40 0-40-40z" fill="#C9A24E"/></svg><p>2027_agora_vai_FINAL</p></div>')+g);
case'ria':return c('r q cream',w(h+'<div class="ia"><small>Versão 14</small>Eu te falei que a vírgula<u>,</u> fica<u>,</u> aqui<u>,</u> Claude.</div>')+g);
case'rchat':return c('r q cream',w(h+'<div class="ch"><p class="i">Oi, quanto custa?</p><p class="o">Oi! Que bom falar com você. Me conta um pouquinho do seu negócio?</p><small>visualizado ✓✓</small></div>')+g);
case'rcall':return c('r q cream',w(h+'<div class="ca"><span>chamada em andamento</span><b>47:12</b><i></i></div>')+g);
}};
window.fit=()=>{const c=document.querySelector('.c'),w=c.querySelector('.w');if(!w||c.matches('.rf'))return 1;let k=1;const bad=()=>w.scrollHeight>w.clientHeight+1||w.scrollWidth>w.clientWidth+1||w.firstElementChild.getBoundingClientRect().top<w.getBoundingClientRect().top-1;while(bad()&&k>.6){k-=.03;c.style.setProperty('--k',k)}return k};
