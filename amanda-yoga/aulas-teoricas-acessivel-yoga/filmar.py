"""filmar.py page.html out.mp4 t0 t1 [fps]  |  filmar.py page.html --stills t1 t2 ...
Avança o relógio da página (render(t)) e grava JPEGs num ffmpeg; repete o quadro anterior quando nada mudou."""
import sys, subprocess
from playwright.sync_api import sync_playwright
page_path = sys.argv[1]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files', '--force-device-scale-factor=1'])
    pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    pg.goto('file://' + page_path); pg.wait_for_timeout(1200)
    pg.evaluate('document.fonts.ready')
    if sys.argv[2] == '--stills':
        for t in sys.argv[3:]:
            pg.evaluate(f'render({t})'); pg.screenshot(path=f'/tmp/st_{t}.jpg', type='jpeg', quality=80)
    else:
        out, t0, t1 = sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); fps = float(sys.argv[5]) if len(sys.argv) > 5 else 30
        enc = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-framerate', str(fps), '-i', '-',
                                '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-threads', '1', out], stdin=subprocess.PIPE)
        n = int(round((t1 - t0) * fps)); last = None; buf = None; shots = 0
        for i in range(n):
            sig = pg.evaluate(f'render({t0 + i / fps})')
            if sig != last or buf is None:
                buf = pg.screenshot(type='jpeg', quality=88); last = sig; shots += 1
            enc.stdin.write(buf)
        enc.stdin.close(); enc.wait(); print('frames', n, 'shots', shots)
    b.close()
