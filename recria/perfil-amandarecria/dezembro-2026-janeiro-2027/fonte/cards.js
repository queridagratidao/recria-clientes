const f=s=>(s||'').replace(/"([^"]+)"/g,'“$1”').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/\*(.+?)\*/g,'<em>$1</em>');
const ps=s=>s?'<div class="b">'+f(s).split('\n\n').map(x=>'<p>'+x.replace(/\n/g,'<br>')+'</p>').join('')+'</div>':'';
const PH={a:['amanda-a.jpg','1210px','50% 0'],a2:['amanda-a.jpg','1500px','49% 6%'],b:['amanda-b.jpg','1370px','48% 0']};
const ph=(k,z)=>{const[p,w,o]=PH[k];return `<div class="ph" style="background-image:url(${p});background-size:${z||w} auto;background-position:${o}"></div>`};
const sg=(a='<i>→</i>')=>`<div class="sg"><span>@amandarecria</span>${a}</div>`;
const fade=(a,b)=>`<div class="ov" style="background:linear-gradient(180deg,rgba(23,17,11,0) ${a}%,rgba(23,17,11,.88) ${b}%,#17110B 100%)"></div>`;
window.card=(p,i)=>{const s=p.slides[i],h=`<div class="h">${f(s.h)}</div>`,last=i===p.slides.length-1,g=sg(last?'':undefined),bg=s.bg||'dark';
const c=(cls,x)=>`<div class="c ${cls}">${x}</div>`,w=x=>`<div class="w">${x}</div>`;
switch(s.t){
case'foto':return c('nx',ph('b'));
case'capa':return c('capa',ph(s.f)+fade(46,76)+w(h+`<div class="s">${f(s.s)}</div>`)+g);
case'cta':return s.f?c('ctaf capa',ph(s.f)+fade(40,66)+w(h+ps(s.b)+`<div class="pill">${s.p}</div>`)+g):c(bg,w(h+ps(s.b)+`<div class="pill">${s.p}</div>`)+g);
case'txt':return c(bg+(s.big?' big':''),w(h+ps(s.b))+g);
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
