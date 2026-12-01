import re, json, html, ast
import markdown
REPO='/home/claude/recria-clientes/camila-sartori'
S='/tmp/claude-0/-home-claude/b2736a22-a7a5-5ef9-a4fc-d023deb3f6f7/scratchpad'
e=lambda s:html.escape(s).replace('\n','<br>')

DROP=re.compile(r'(Automação|Como testar|O que NÃO|Calendário de anúncios|Como usar|Palavra do CTA|Públicos|Lista consolidada)',re.I)
def clean_md(path, skip_title=True):
    L=open(path).read().split('\n'); out=[]; skip_lvl=None
    for ln in L:
        m=re.match(r'^(#+)\s+(.*)',ln)
        if m:
            lvl=len(m.group(1))
            if skip_lvl and lvl<=skip_lvl: skip_lvl=None
            if not skip_lvl and DROP.search(m.group(2)): skip_lvl=lvl; continue
            if skip_title and lvl==1: continue
        if skip_lvl: continue
        if 'VALIDAR CAMILA' in ln and (ln.lstrip().startswith('⚠') or ln.lstrip().startswith('> ⚠')): continue
        if 'Etiqueta das 10 primeiras' in ln or ln.lstrip().startswith('*Por que é verdade') or ln.lstrip().startswith('⚠') or ln.lstrip().startswith('> ⚠'): continue
        ln=re.sub(r'\s*⚠️?\s*\[(CHECAR|VALIDAR)[^\]]*\]','',ln)
        ln=ln.replace('automação Youze','automação de mensagens').replace('no Youze','na automação').replace('Youze','automação')
        ln=re.sub(r'\s*⚠️?\s*\[VALIDAR CAMILA[^\]]*\]','',ln)
        ln=ln.replace(', em formato de mentoria','').replace(' em formato de mentoria','').replace('mentoria','acompanhamento em grupo')
        ln=re.sub(r'`(\[\d\d:\d\d\])`',r'<span class="tc">\1</span>',ln)
        out.append(ln)
    return markdown.markdown('\n'.join(out),extensions=['tables'])

def py_reels(path):
    src=open(path).read(); items=[]
    for m in re.finditer(r'add_day\("([^"]*Reel[^"]*)",\s*\[\s*(dict\(.*?\)),\s*\]\)',src,re.S):
        d=eval(m.group(2),{'dict':dict})
        items.append((m.group(1).split(',')[0],d))
    return items

def nov_posts():
    h=open(S+'/nov/index.html').read();i=h.index('const P=')+8;j=h.index(';\nconst OLD',i)
    return json.loads(h[i:j])

sec=[]
def section(num,title,sub,body):
    sec.append(f'<section class="part"><div class="pn">PARTE {num}</div><h1>{title}</h1><p class="lead">{sub}</p>{body}</section>')

def script_card(title,meta,lines=None,text=None,cap=None,tag=None):
    b=f'<div class="sc"><div class="sh"><h3>{e(title)}</h3>'+(f'<span class="tag">{tag}</span>' if tag else '')+'</div>'
    if meta: b+=f'<div class="meta">{meta}</div>'
    if lines: b+='<ol class="tp">'+''.join(f'<li>{e(l)}</li>' for l in lines)+'</ol>'
    if text: b+=f'<div class="txt">{e(text)}</div>'
    if cap: b+=f'<div class="cap"><b>Legenda</b><br>{e(cap)}</div>'
    return b+'</div>'

# Part 1: ads July
section(1,'Anúncios e vídeos de feed','Julho de 2026 · 5 roteiros de anúncio (até 2 min) e 3 vídeos de feed por etapa do funil. Cada roteiro parte de uma dor concreta, liga a dor a um padrão (Terapia do Esquema e TCC), mostra o desejo do outro lado e só então apresenta a psicóloga.',
 f'<div class="md">{clean_md(REPO+"/roteiros-e-calendario-anuncios.md")}</div>')
# Part 2: short ads August
section(2,'Anúncios curtos para teleprompter','Agosto de 2026 · 2 vídeos de até 1 minuto: um leva para o grupo VIP no WhatsApp e o outro faz a venda direta do curso.',
 f'<div class="md">{clean_md(REPO+"/roteiros-anuncios-video-curto.md")}</div>')
# Part 3: reels
b=''
for f in ['instagram_julho_fonte.py','instagram_agosto_fonte.py']:
    for date,d in py_reels(REPO+'/calendario-fonte/'+f):
        b+=script_card(f'{date} · {d["headline"][:80]}{"…" if len(d["headline"])>80 else ""}',e(f'{d.get("formato","")} · Cenário: {d.get("cenario","")}'),lines=d['roteiro'],cap=d.get('legenda'),tag='Reels falado')
P=nov_posts()
for p in P:
    if p.get('script') and p['t']=='reel':
        meta=e(' · '.join(x for x in [p.get('dur') and 'Duração: '+p['dur'], p.get('scene') and 'Cena: '+p['scene']] if x))
        b+=script_card(f'{p["d"]} · {p["hook"].replace(chr(10)," ")}',meta,text=p['script'],cap=p.get('cap'),tag=p['k'])
br=[p for p in P if p['t']=='reel' and not p.get('script')]
if br:
    b+='<div class="sc"><div class="sh"><h3>Ganchos curtos (B-roll e trends, 6 a 10 s)</h3><span class="tag">Texto na tela</span></div><table><tr><th>Data</th><th>Texto na tela</th><th>Cena</th></tr>'+''.join(f'<tr><td>{p["d"]}</td><td>{e(p["hook"])}</td><td>{e(p.get("scene") or "")}</td></tr>' for p in br)+'</table></div>'
section(3,'Reels para o feed','Julho a novembro de 2026 · vídeos falados, reacts com conclusão de especialista, teatrinho e ganchos curtos para B-roll e trends. Todos com legenda pronta.',b)
# Part 4: funil aula gratuita
b=''
for f,t in [('02-anuncio-aula-padrao.md','Anúncio-aula para tráfego frio'),('06-anuncios-4-ganchos.md','Anúncios-aula com 4 ganchos (amor, família, amigas, trabalho)'),('05-anuncio-remarketing.md','Anúncio-aula de remarketing'),('09-roteiro-vsl-v3.md','Roteiro completo da VSL (cerca de 21 minutos)')]:
    b+=f'<div class="sub"><h2>{t}</h2><div class="md">{clean_md(REPO+"/vsl-aula-gratuita/"+f)}</div></div>'
section(4,'Funil "Aula Gratuita que Vende"','Novembro de 2026 · conceito "O Padrão de Casa": anúncios-aula que entregam valor de verdade e levam para uma VSL de cerca de 21 minutos, organizada em blocos com tempo, indicação de edição e B-roll.',b)
# Part 5: extras
src=open(REPO+'/social-media/dezembro-2026/fonte/pdf.py').read()
ROT=ast.literal_eval(re.search(r'ROT=(\[.*?\])\nrot=',src,re.S).group(1))
ROTCAP=ast.literal_eval(re.search(r'ROTCAP=(".*?")\n',src,re.S).group(1))
b=script_card('Apego ansioso × apego evitativo','Vídeo falado · até 3 minutos (cerca de 2min30) · pedido nos comentários',text='\n\n'.join(f'{t.upper()}\n{x}' for t,x in ROT),cap=ROTCAP,tag='Roteiro educativo')
ROTG="Eu queria vir aqui agradecer vocês por este ano inteiro de caminhada juntas.\n\nA gente falou sobre autoestima, sobre relacionamentos, sobre emoções, e eu espero de coração que alguma coisa deste ano tenha feito sentido para a sua vida.\n\nAgora é hora de descansar, celebrar e aproveitar quem vocês amam. Não se cobrem por nada neste período, nem por manter rotina, nem por \"aproveitar direito\". Só vivam o momento.\n\nA gente se reencontra por aqui com conteúdo novo já no dia 4 de janeiro. Um brinde a tudo o que vocês construíram em 2026, e ao que vem por aí. Boas festas!"
b+=script_card('Mensagem de boas festas para a comunidade','Vídeo ou áudio de até 90 segundos para o grupo de WhatsApp',text=ROTG,tag='Comunidade')
DZ=json.load(open(S+'/dez/dez.json')) if False else None
section(5,'Roteiros extras','Dezembro de 2026 · um roteiro educativo para gravar com calma e uma mensagem de fim de ano para a comunidade no WhatsApp.',b)

toc=''.join(f'<li><span>Parte {i+1}</span> {t}</li>' for i,t in enumerate(['Anúncios e vídeos de feed','Anúncios curtos para teleprompter','Reels para o feed','Funil "Aula Gratuita que Vende"','Roteiros extras']))
CSS=open(S+'/port/style.css').read()
H=f'''<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<section class="cover"><div class="fl">✿</div><div class="pn">PORTFÓLIO DE ROTEIROS</div><h1 class="big">Roteiros para vídeo</h1><p class="who">Cliente: Camila Sartori · Psicóloga (@psicamilasartori)<br>Nicho: saúde emocional e autoconhecimento para mulheres</p>
<div class="box"><b>O que tem aqui</b><p>Roteiros escritos para a psicóloga gravar entre julho e dezembro de 2026: anúncios pagos, Reels orgânicos, um funil completo com anúncio-aula e VSL, e roteiros educativos. Todos seguem o Código de Ética do psicólogo: sem promessa de resultado, sem sensacionalismo e sem expor pacientes.</p>
<ol class="toc">{toc}</ol></div><p class="by">Roteiros e estratégia de conteúdo: Amanda Moraes · Agência Recria</p></section>
{''.join(sec)}</body></html>'''
open(S+'/port/roteiros.html','w').write(H)
print('ok',len(H))
