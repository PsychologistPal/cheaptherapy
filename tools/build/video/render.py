"""Renders a site video. Usage: python3 render.py <key> [--stills]"""
import os, subprocess, sys
from playwright.sync_api import sync_playwright
here = os.path.dirname(os.path.abspath(__file__)); key = sys.argv[1]; FPS, DUR = 30, 24
out = os.path.join(here, "..", "..", "..", "assets", "video"); os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome"); pg = b.new_page(viewport={"width": 1920, "height": 1080})
    pg.goto("file://" + os.path.join(here, "film.html")); pg.evaluate("async()=>{await document.fonts.load('700 40px B');await document.fonts.load('500 40px F');for(const s of ['chairs']){const i=new Image();i.src='../img/'+s+'.svg';await i.decode()}}")
    def shot(t, **k):
        pg.evaluate("([k,t])=>{draw(k,t);return Promise.all([...document.images].map(i=>i.decode()))}", [key, t]); return pg.screenshot(type="jpeg", quality=92, **k)
    if "--stills" in sys.argv:
        for i, t in enumerate([1.9, 7, 11.3, 15, 19.2, 22.5]): shot(t, path=f"/tmp/w/{key}-{i}.jpg")
    else:
        tmp = f"/tmp/w/{key}.part.mp4"
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", tmp], stdin=subprocess.PIPE)
        for n in range(FPS * DUR): ff.stdin.write(shot(n / FPS))
        ff.stdin.close(); assert ff.wait() == 0
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-i", "/tmp/w/music.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-t", str(DUR), os.path.join(out, key + ".mp4")], check=True)
    b.close()
