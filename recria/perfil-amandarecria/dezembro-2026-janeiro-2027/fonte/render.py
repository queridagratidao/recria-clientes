import json,os,shutil
from posts import P as _P,R
P=_P+R
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));O=H+'/../posts';I=H+'/../feed-instagram/img'
open(H+'/_r.html','w').write('<meta charset=utf8><link rel=stylesheet href=cards.css><body><script src=cards.js></script>')
shutil.rmtree(O,ignore_errors=True);[os.remove(I+'/'+x) for x in os.listdir(I) if x!='perfil.jpg']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');g=b.new_page()
    g.goto('file://'+H+'/_r.html')
    for q in P:
        d=O+'/'+q['pasta'];os.makedirs(d,exist_ok=True)
        for i,s in enumerate(q['slides']):
            hh=1920 if q['pasta'].endswith('capa') else 1350
            g.set_viewport_size(dict(width=1080,height=hh))
            g.evaluate('([p,i])=>{document.body.innerHTML=card(p,i)}',[q,i])
            g.evaluate("Promise.all([document.fonts.ready,...['a','b'].map(x=>{const m=new Image;m.src='amanda-'+x+'.jpg';return m.decode()})]).then(()=>1)")
            g.evaluate("Promise.all([...document.images].map(m=>m.decode()))").__class__;k=g.evaluate('fit()')
            f=f'{d}/card-{i+1:02d}.png';g.screenshot(path=f)
            if k<1:print(q['pasta'],i+1,'k',round(k,2))
            t=('r' if q['pasta'].endswith('capa') else '')+q['pasta'][:5]
            if i==0:os.system(f"convert {f} -resize 760x -quality 84 {I}/{t}.jpg")
        if len(q['slides'])>1:os.system(f"convert {d}/card-*.png -resize 760x +append -quality 82 {I}/{t}-cards.jpg")
    print(g.evaluate("['700 20px PF','italic 700 20px PF','400 20px LO','600 20px LO'].map(x=>document.fonts.check(x))"))
os.remove(H+'/_r.html')
