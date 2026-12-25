#!/usr/bin/env python3
"""Renderizador local: spec.json -> template.html -> Chrome sem janela -> ffmpeg -> mp4 (1080x1920, 30 fps).

Substitui o kit original, que usava o HyperFrames. Nao baixa nada e nao envia dados: serve os arquivos em 127.0.0.1.
Usado pelos build.py de cada estilo:  build.py <spec.json> [--snap 1.5,3.2] [--fps 30]
"""
import functools
import http.server
import json
import shutil
import subprocess
import sys
import threading
from pathlib import Path

KIT = Path(__file__).resolve().parent
W, H = 1080, 1920


def chrome():
    for n in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser'):
        if shutil.which(n):
            return shutil.which(n)
    return None                                   # cai no Chromium do Playwright


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


def prepare(template, spec, dur, work):
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    html = Path(template).read_text(encoding='utf-8')
    data = json.dumps(spec, ensure_ascii=False).replace('</', '<\\/')
    (work / 'index.html').write_text(html.replace('__SPEC__', data).replace('__DURATION__', f'{dur:.3f}'), encoding='utf-8')
    shutil.copytree(KIT / 'fonts', work / 'fonts')
    shutil.copytree(KIT / 'vendor', work / 'vendor')


def frames(work, times, emit):
    from playwright.sync_api import sync_playwright
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=str(work)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    errors = []
    try:
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path=chrome(), args=['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'])
            page = b.new_page(viewport={'width': W, 'height': H})
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.on('requestfailed', lambda r: errors.append(f'nao carregou: {r.url}'))
            page.add_init_script("""window.__ready = false;
              const add = window.addEventListener.bind(window);
              window.addEventListener = (n, f, o) => { add(n, f, o); if (n === 'hf-seek') setTimeout(() => { window.__ready = true; }, 0); };""")
            page.goto(f'http://127.0.0.1:{srv.server_port}/index.html')
            try:
                page.wait_for_function('window.__ready', timeout=120000)
            except Exception:
                sys.exit('a cena nao carregou:\n' + '\n'.join(errors[:10]))
            page.evaluate('document.fonts.ready.then(() => 1)')
            for i, t in enumerate(times):
                page.evaluate("t => { window.dispatchEvent(new CustomEvent('hf-seek', {detail: {time: t}})); }", t)
                emit(i, t, page.screenshot(type='jpeg', quality=95))
            b.close()
    finally:
        srv.shutdown()
    if errors:
        sys.exit('erros na pagina:\n' + '\n'.join(errors[:10]))


def sheet(video, out, dur, n=6):
    """folha de conferencia; a moldura vermelha e a area que os botoes das redes nao cobrem"""
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(video), '-vf',
                    f'fps={n / dur:.5f},scale=270:480,drawbox=x=25:y=55:w=220:h=320:color=red@0.8:t=2,tile={n}x1',
                    '-frames:v', '1', str(out)], check=True)


def build(template, defaults, duration=lambda spec: 4.0, three=False, check=None):
    args = sys.argv[1:]
    if not args or args[0] in ('-h', '--help'):
        sys.exit(f'uso: {Path(sys.argv[0]).name} <spec.json> [--snap 1.5,3.2] [--fps 30]')
    path = Path(args[0]).resolve()
    opt = lambda k: args[args.index(k) + 1] if k in args else None
    spec = json.loads(path.read_text(encoding='utf-8'))
    for k, v in defaults.items():
        spec.setdefault(k, v)
    if check:
        check(spec)
    dur = duration(spec) + float(spec.get('hold', 0))
    fps = int(opt('--fps') or 30)
    out = Path(spec['out']) if spec.get('out') else path.with_suffix('.mp4')
    out = out if out.is_absolute() else path.parent / out
    if spec.get('template'):                      # copia do template com uma cena nova, ao lado do spec
        template = (path.parent / spec['template']).resolve()
    work = path.parent / '.work' / out.stem
    prepare(template, spec, dur, work)
    if opt('--snap'):
        d = out.with_suffix('.snaps')
        d.mkdir(parents=True, exist_ok=True)
        frames(work, [float(x) for x in opt('--snap').split(',')], lambda i, t, jpg: (d / f't{t:05.2f}.jpg').write_bytes(jpg))
        print(f'quadros em {d}')
        return
    n = round(dur * fps)
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', str(fps), '-i', '-',
                           '-vf', 'scale=in_range=full:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-crf', '17',
                           '-movflags', '+faststart', str(out)], stdin=subprocess.PIPE)

    def emit(i, t, jpg):
        ff.stdin.write(jpg)
        if i % 30 == 0:
            print(f'quadro {i}/{n}', flush=True)
    frames(work, [i / fps for i in range(n)], emit)
    ff.stdin.close()
    if ff.wait():
        sys.exit('o ffmpeg falhou')
    sheet(out, out.with_suffix('.sheet.jpg'), dur)
    print(f'pronto: {out}')
