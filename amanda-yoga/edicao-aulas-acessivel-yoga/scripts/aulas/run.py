import sys, os, subprocess, importlib.util, numpy as np, cv2
sys.path.insert(0, '/home/claude'); sys.path.insert(0, os.getcwd())
os.chdir(os.getcwd())
spec = importlib.util.spec_from_file_location('proc', '/home/claude/aulas/process_base.py')
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
import cfg
P.TITLE = cfg.TITLE
W, H = 1920, 1080
def full(fr, t):
    o, _ = P.fix(fr, t)
    return cfg.post(o, t)
if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'preview':
        for t in map(float, sys.argv[2:]):
            subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', str(t), '-i', 'in.mp4', '-frames:v', '1', '-y', '/tmp/pin.png'])
            o = full(cv2.imread('/tmp/pin.png'), t)
            cv2.imwrite(f'/tmp/pv_{os.path.basename(os.getcwd())}_{t}.jpg', cv2.resize(o, (960, 540)))
    else:
        start = float(sys.argv[2]); nfr = int(sys.argv[3]); outp = sys.argv[4]
        dec = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-threads', '1', '-ss', str(start), '-i', 'in.mp4', '-frames:v', str(nfr),
                                '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE, bufsize=10**8)
        enc = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30000/1001',
                                '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23', '-pix_fmt', 'yuv420p', '-threads', '1', outp], stdin=subprocess.PIPE)
        n = 0; fs = W * H * 3
        while True:
            buf = dec.stdout.read(fs)
            if len(buf) < fs: break
            fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).copy()
            enc.stdin.write(full(fr, start + n * 1001 / 30000.0).tobytes()); n += 1
            if n % 300 == 0: print(n, flush=True)
        enc.stdin.close(); enc.wait(); print('done', n)
