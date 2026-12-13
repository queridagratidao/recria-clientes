import sys; sys.path.insert(0, '/home/claude/aulas')
from common import *
SS, TO = 10.0, 390.7
CUTS = [(234.0, 246.0)]
TITLE = title(['Bhujangasana', 'Cobra'], 30.0)
BEN = ben('Benefícios', ['Fortalece a coluna e a lombar', 'Abre o peito e os ombros', 'Melhora a postura', 'Amplia a respiração e dá energia'], 247.0)
Z = Zoom(147.0, 178.0, (960, 665), 1.3, 1.2)
def cobra(d, m, t):
    label(d, (W / 2, 40), 'COBRA · Bhujangasana', 42, 'ma')
    lab_arrow(d, m, (1060, 735), 'Peito abre e sobe', (60, -120), (40, 0), anchor='la')
    lab_arrow(d, m, (1018, 700), 'Ombros longe\ndas orelhas', (-110, -150), (-20, 0), anchor='ra')
    lab_arrow(d, m, (920, 875), 'Quadril fica\napoiado no chão', (-60, 150), (0, 0))
    lab_arrow(d, m, (600, 895), 'Dorso dos pés no chão\n(pernas ativas)', (-20, -150), (0, 0))
    lab_arrow(d, m, (1120, 905), 'Mãos abaixo dos ombros,\ncotovelos perto do corpo', (110, 60), (10, 0), anchor='la')
post = make_post([(Z, [(148.5, 178.0, cobra)])], BEN)
