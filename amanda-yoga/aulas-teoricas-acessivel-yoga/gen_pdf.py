"""gen_pdf.py <pasta_aula> : lê <pasta>/conteudo.py (NUM, TITULO, TITULO_CAPA, SUB, ROD, PAGINAS) e gera apostila.html + PDF."""
import sys, importlib.util, re
from playwright.sync_api import sync_playwright
d = sys.argv[1].rstrip('/')
spec = importlib.util.spec_from_file_location('c', f'{d}/conteudo.py'); C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)
B = '/home/claude/teoria/'
head = open(B + 'apostila_head.html').read()
capa = open(B + 'capa_block.html').read()
cv = getattr(C, 'COVER', None)
if cv: capa = capa.replace('<section class="page cover">', f'<section class="page cover" style="background:linear-gradient(160deg,{cv[0]} 0%,{cv[1]} 100%)">')
capa = re.sub(r'MATERIAL DE APOIO · AULA \d', f'MATERIAL DE APOIO · AULA {C.NUM}', capa)
capa = re.sub(r'<h1>.*?</h1>', f'<h1>{C.TITULO_CAPA}</h1>', capa, flags=re.S)
capa = re.sub(r'<div class="sub">.*?</div>', f'<div class="sub">{C.SUB}</div>', capa, flags=re.S)
autora = open(B + 'autora_block.html').read().replace('src="foto_autora.jpg"', 'src="../foto_autora.jpg"')
autora = re.sub(r'<span>AULA [^<]*</span>', f'<span>{C.ROD}</span>', autora)
LEG = '<div class="legal">Material de uso pessoal e exclusivo de alunos do Acessível Yoga. Proibida a reprodução, o compartilhamento e a comercialização. · Instagram @queridagratidaoyoga</div>'
out = [head, capa, autora]
for i, (body, style) in enumerate(C.PAGINAS):
    n = i + 3
    out.append(f'<section class="page" {style}>\n{body}\n<div class="foot"><b style="display:flex;align-items:center;gap:2mm"><img src="../logo_foot.svg" style="height:6mm">Acessível Yoga</b><span>{C.ROD}</span><span>{n}</span></div>\n{LEG}\n</section>\n')
out.append('</body></html>')
html = '\n'.join(out)
open(f'{d}/apostila.html', 'w').write(html)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
    pg = b.new_page(); pg.goto(f'file://{d}/apostila.html'); pg.wait_for_timeout(1000)
    pg.pdf(path=f'{d}/{C.ARQ}', format='A4', print_background=True); b.close()
import pymupdf, PIL.Image as I
doc = pymupdf.open(f'{d}/{C.ARQ}'); ims = []
for i in range(doc.page_count):
    pix = doc[i].get_pixmap(dpi=40); ims.append(I.frombytes('RGB', [pix.width, pix.height], pix.samples))
w, h = ims[0].size; cols = 5; rows = (len(ims) + cols - 1) // cols
S = I.new('RGB', (w * cols, h * rows), 'white')
for i, im in enumerate(ims): S.paste(im, ((i % cols) * w, (i // cols) * h))
S.save('/tmp/pdf_prev.jpg'); print(doc.page_count, 'páginas')
