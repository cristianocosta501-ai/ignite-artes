import sys, pathlib
from playwright.sync_api import sync_playwright
# uso: shot.py escala largura altura saida_dir arquivos...
esc, w, h, out = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), pathlib.Path(sys.argv[4]); out.mkdir(exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": w, "height": h}, device_scale_factor=esc)
    for f in sys.argv[5:]:
        pg.goto(pathlib.Path(f).resolve().as_uri()); pg.wait_for_timeout(250); pg.evaluate("document.fonts.ready")
        pg.screenshot(path=str(out / (pathlib.Path(f).stem + ".png")), clip={"x":0,"y":0,"width":w,"height":h})
    b.close()
