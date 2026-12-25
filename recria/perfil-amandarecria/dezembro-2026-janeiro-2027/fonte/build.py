import json,os,datetime
from posts import P,R
H=os.path.dirname(os.path.abspath(__file__));O=H+'/../feed-instagram'
D=[]
for p in P+R:
    q={k:p[k] for k in('d','dow','k','dur','pil','tema','cta','fix','obs','cena','tela','fala','cap','pasta','prod') if p.get(k)}
    dt=datetime.date.fromisoformat(p['d']);assert ['Seg','Ter','Qua','Qui','Sex','Sáb'][dt.weekday()]==p['dow']
    q['n']=len(p['slides']);q['r']=int(p in R);D.append(q)
s=open(H+'/pagina.html').read().replace('/*DADOS*/',json.dumps(D,ensure_ascii=False).replace('</','<\\/'))
open(O+'/index.html','w').write(s)
