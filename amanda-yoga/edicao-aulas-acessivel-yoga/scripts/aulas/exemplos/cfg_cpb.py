import sys; sys.path.insert(0, '/home/claude/aulas')
from common import *
SS, TO = 7.7, 365.0
TITLE = title(['Adho Mukha Svanasana', 'Cachorro olhando para baixo'], 30.0, size=50)
BEN = ben('Benefícios', ['Alonga a parte de trás das pernas', 'Fortalece braços e ombros', 'Alonga e descomprime a coluna', 'Fortalece mãos e articulações', 'Acalma a mente e revigora'], 240.0)
Z = Zoom(148.0, 186.0, (900, 648), 1.25, 1.2)
def cpb(d, m, t):
    label(d, (W / 2, 40), 'CACHORRO OLHANDO PARA BAIXO · Adho Mukha Svanasana', 40, 'ma')
    h = m((870, 570)); arrow(d, h, h + np.float32([-20, -130]))
    label(d, (h[0] - 20, h[1] - 250), 'Quadril sobe\n(bumbum para o teto)', 32, 'ma')
    a, b = m((905, 590)), m((1015, 765)); dashed(d, a + np.float32([25, -15]), b + np.float32([25, -15]), col=ACC, w=5)
    label(d, (b[0] + 90, b[1] - 360), 'Coluna alongada\ne alinhada', 32, 'la')
    lab_arrow(d, m, (1085, 905), 'Palmas das mãos\nfirmes no chão', (170, 30), (10, -30), anchor='la')
    lab_arrow(d, m, (725, 935), 'Solas dos pés para o chão\n(tudo bem se o calcanhar\nnão encostar)', (-170, 20), (-10, -40), anchor='ra')
    lab_arrow(d, m, (985, 800), 'Cabeça relaxada\nentre os braços', (200, 0), (10, -30), anchor='la')
def tag(txt, size=34):
    def f(d, m, t): label(d, (40, 540), txt, size, 'la')
    return f
ZT = Zoom(303.2, 356.0, (960, 540), 1.0, 0.3)
post = make_post([(Z, [(150.0, 186.0, cpb)]),
    (ZT, [(303.7, 319.5, tag('Adaptação: dobre levemente os joelhos\nse ainda não consegue esticar totalmente\nas pernas ou apoiar os pés no chão')),
          (320.7, 334.0, tag('Outra opção: dobre um joelho\nde cada vez, como se pedalasse')),
          (342.7, 355.5, tag('Adaptação: desça e suba os calcanhares\npara o corpo ir se acostumando'))])], BEN)
