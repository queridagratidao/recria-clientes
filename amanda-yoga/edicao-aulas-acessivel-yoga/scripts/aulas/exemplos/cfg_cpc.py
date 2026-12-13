import sys; sys.path.insert(0, '/home/claude/aulas')
from common import *
SS, TO = 9.9, 361.3
TITLE = title(['Urdhva Mukha Svanasana', 'Cachorro olhando para cima'], 30.0, size=46)
BEN = ben('Benefícios', ['Fortalece braços, punhos e costas', 'Abre o peito e os ombros', 'Melhora a postura', 'Fortalece articulações, mãos e pés', 'Revigora e combate o cansaço'], 182.0)
Z = Zoom(118.0, 156.5, (900, 648), 1.25, 1.2)
def cobra(d, m, t):
    label(d, (W / 2, 40), 'Na COBRA o quadril fica no chão', 40, 'ma')
    lab_arrow(d, m, (960, 845), 'Quadril apoiado\nno chão', (40, 130), (0, 0))
def cima(d, m, t):
    label(d, (W / 2, 40), 'CACHORRO OLHANDO PARA CIMA · Urdhva Mukha Svanasana', 40, 'ma')
    lab_arrow(d, m, (905, 845), 'Quadril e coxas\nfora do chão', (30, 130), (0, 0))
    lab_arrow(d, m, (632, 893), 'Peso no dorso dos pés\n(pés ativos)', (-30, -170), (0, 0))
    lab_arrow(d, m, (1112, 890), 'Braços estendidos,\nmãos abaixo dos ombros', (150, 40), (10, -30), anchor='la')
    lab_arrow(d, m, (1095, 705), 'Peito aberto,\nolhar à frente', (140, -90), (10, 0), anchor='la')
ZT = Zoom(243.5, 263.0, (960, 540), 1.0, 0.3)
def adapt(d, m, t): label(d, (40, 540), 'Adaptações', 40, 'la')
post = make_post([(Z, [(119.5, 133.0, cobra), (144.0, 156.0, cima)]), (ZT, [(244.0, 262.5, adapt)])], BEN)
