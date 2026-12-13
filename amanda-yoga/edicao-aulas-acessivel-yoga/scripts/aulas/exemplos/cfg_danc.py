import sys; sys.path.insert(0, '/home/claude/aulas')
from common import *
SS, TO = 35.8, 529.9
TITLE = title(['Natarajasana', 'Dançarino'], 38.0)
BEN = ben('Benefícios', ['Melhora o equilíbrio e a concentração', 'Alonga coxa, quadril e ombros', 'Fortalece pernas e tornozelos', 'Abre o peito e melhora a postura'], 256.0)
Z = Zoom(211.0, 247.5, (900, 600), 1.2, 1.2)
def curto(d, m, t):
    label(d, (W / 2, 40), 'DANÇARINO · Natarajasana  —  comece com pouca inclinação', 40, 'ma')
    lab_arrow(d, m, (767, 623), 'Mão segura o pé\n(ou o tornozelo)', (-190, 40), (-10, -30), anchor='ra')
    lab_arrow(d, m, (900, 743), 'Joelho aponta\npara o chão', (170, 30), (10, -30), anchor='la')
    lab_arrow(d, m, (880, 865), 'Perna de apoio firme', (-200, 40), (-10, -25), anchor='ra')
    lab_arrow(d, m, (1100, 417), 'Braço alonga para a frente,\nmão em Jnana Mudra', (60, -120), (0, 0))
def fundo(d, m, t):
    label(d, (W / 2, 40), 'Com mais equilíbrio, amplie a inclinação', 40, 'ma')
    p = m((745, 478)); curved_arrow(d, [p + np.float32([10, 60]), p + np.float32([-40, -10]), p + np.float32([-60, -100])])
    label(d, (p[0] - 90, p[1] - 220), 'Perna sobe e\nvai para trás', 32, 'ra')
    lab_arrow(d, m, (1000, 505), 'Tronco inclina\npara a frente', (60, 160), (0, 0))
    lab_arrow(d, m, (1180, 517), 'Braço alonga\npara a frente', (40, -130), (0, 0))
    lab_arrow(d, m, (880, 865), 'Perna de apoio firme', (-200, 40), (-10, -25), anchor='ra')

def tag(txt, size=36):
    def f(d, m, t): label(d, (40, 560), txt, size, 'la')
    return f
def top(txt):
    def f(d, m, t): label(d, (W / 2, 40), txt, 40, 'ma')
    return f
def teto(d, m, t):
    label(d, (W / 2, 40), 'Segura(o)? Afaste a panturrilha da coxa\ne leve o pé em direção ao teto', 40, 'ma')
    p = m((745, 478)); arrow(d, p + np.float32([0, -10]), p + np.float32([-10, -150]))
    lab_arrow(d, m, (880, 865), 'Perna de apoio firme', (-200, 40), (-10, -25), anchor='ra')
def mudra(d, m, t):
    label(d, (W / 2, 40), 'Jnana Mudra · polegar e indicador unidos', 42, 'ma')
    label(d, (40, 880), 'Mudras são gestos com as mãos usados no yoga.\nA palavra em sânscrito não tem tradução exata.', 36, 'la')
ZT = Zoom(147.3, 181.0, (960, 540), 1.0, 0.3)
ZM = Zoom(190.5, 203.8, (1020, 420), 1.3, 1.0)
post = make_post([
    (ZT, [(147.8, 172.0, tag('Passo 1: segure o pé com a mão\n(joelho aponta para o chão)\n\nConseguiu se equilibrar?\nEntão passe para o passo 2')),
          (172.8, 181.0, tag('Passo 2: estique o braço para a frente\ne contraia a perna'))]),
    (ZM, [(191.0, 203.8, mudra)]),
    (Z, [(212.5, 224.7, curto),
         (225.0, 230.0, top('Equilibrada(o) e segura(o)? Incline com calma,\naos poucos, mantendo todo o alinhamento')),
         (230.2, 240.6, fundo), (240.8, 244.0, teto),
         (244.2, 248.5, top('Para desfazer: volte com calma, sem despencar'))])], BEN)
