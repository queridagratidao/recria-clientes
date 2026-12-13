import sys; sys.path.insert(0, '/home/claude/aulas')
from common import *
SS, TO = 5.9, 417.7
TITLE = title(['Catur Svanasana', 'Golfinho'], 30.0)
BEN = ben('Benefícios', ['Fortalece ombros, braços e core', 'Alonga a parte de trás das pernas', 'Prepara para as invertidas', 'Fortalece mãos e articulações', 'Acalma a mente e traz foco'], 254.0)
A = Zoom(189.0, 246.0, (920, 665), 1.3, 1.2)
B = Zoom(228.5, 244.0, (1064, 694), 1.4, 1.0)
def setup(d, m, t):
    label(d, (W / 2, 40), 'GOLFINHO · Catur Svanasana  —  montando a base', 40, 'ma')
    lab_arrow(d, m, (1090, 895), 'Antebraços e mãos\nparalelos', (160, 40), (10, -30), anchor='la')
    lab_arrow(d, m, (955, 905), 'Cotovelos abaixo\ndos ombros', (-60, 140), (0, 0))
    label(d, (40, 560), 'Monte nesta ordem:\n1º alinhe os braços\n2º depois os joelhos\n3º por último os pés', 34, 'la')
def pose(d, m, t):
    label(d, (W / 2, 40), 'GOLFINHO · Catur Svanasana', 40, 'ma')
    h = m((850, 625)); arrow(d, h, h + np.float32([-20, -130]))
    label(d, (h[0] - 20, h[1] - 250), 'Quadril sobe', 32, 'ma')
    a, b = m((875, 655)), m((965, 800)); dashed(d, a + np.float32([25, -10]), b + np.float32([25, -10]), col=ACC, w=5)
    mid = (a + b) / 2; label(d, (mid[0] + 70, mid[1] - 30), 'Coluna alongada', 32, 'la')
    lab_arrow(d, m, (1090, 895), 'Antebraços e mãos\nparalelos', (160, 40), (10, -30), anchor='la')
    lab_arrow(d, m, (622, 915), 'Pés firmes no chão', (-170, 20), (-10, -25), anchor='ra')
def cabeca(d, m, t):
    label(d, (W / 2, 40), 'A cabeça NÃO encosta no chão', 42, 'ma')
    lab_arrow(d, m, (1003, 838), 'Cabeça no ar, alinhada\nentre os cotovelos', (-230, -130), (-10, 0), anchor='ra')
def tag(txt, size=34):
    def f(d, m, t): label(d, (40, 540), txt, size, 'la')
    return f
TAGS = [(154.9, 176.0, 'Antebraços ativos e paralelos no chão:\nmão com mão, cotovelo com cotovelo.\nEssa é a base do golfinho.'),
        (362.9, 378.0, 'Adaptação para quem ainda está\ndesenvolvendo força para o golfinho')]
def post(frame, t):
    for a_, b_, txt in TAGS:
        al = fade(t, a_, b_)
        if al > 0:
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); label(ImageDraw.Draw(lay), (40, 540), txt, 34, 'la'); frame = composite(frame, lay, al)
    if A.k(t) > 0:
        frame = A.apply(frame, t)
        for a_, b_, fn in ((190.5, 216.0, setup), (216.5, 228.3, pose), (245.0, 247.0, pose)):
            al = fade(t, a_, b_)
            if al > 0:
                lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fn(ImageDraw.Draw(lay), lambda p: A.map(p, t), t); frame = composite(frame, lay, al)
        if B.k(t) > 0:
            frame = B.apply(frame, t)
            al = fade(t, 229.8, 244.0)
            if al > 0:
                lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); cabeca(ImageDraw.Draw(lay), lambda p: B.map(A.map(p, t), t), t); frame = composite(frame, lay, al)
    return BEN.apply(frame, t)
