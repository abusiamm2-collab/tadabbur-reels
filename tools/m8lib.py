"""M8 library (تدبّر). Pillow + numpy + ffmpeg. Fonts download on first use from GitHub google/fonts."""
import os, json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
CR = (250, 244, 228); GDH = (232, 196, 120)
PAGE = 'تدبّر'
LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'page_logo.png')   # copied from the skill's assets/ folder
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts')
_SRC = {'ScheherazadeNew-Bold.ttf': 'scheherazadenew/ScheherazadeNew-Bold.ttf', 'ReemKufi.ttf': 'reemkufi/ReemKufi%5Bwght%5D.ttf',
        'ArefRuqaa-Bold.ttf': 'arefruqaa/ArefRuqaa-Bold.ttf'}
_fc = {}
def F(name, size, wght=None):
    p = os.path.join(FD, name)
    if not os.path.exists(p):
        os.makedirs(FD, exist_ok=True)
        subprocess.run(['curl', '-sL', '-o', p, 'https://raw.githubusercontent.com/google/fonts/main/ofl/' + _SRC[name]], check=True)
    k = (name, int(size), wght)
    if k not in _fc:
        f = ImageFont.truetype(p, int(size), layout_engine=ImageFont.Layout.RAQM)
        if wght:
            try: f.set_variation_by_axes([wght])
            except Exception: pass
        _fc[k] = f
    return _fc[k]
Q = lambda s: F('ScheherazadeNew-Bold.ttf', s)          # Quran text (renders Uthmani + waqf marks correctly)
def wl(f, s): return f.getlength(s, direction='rtl', language='ar')
def ease(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def star8(d, x, y, s, col):
    d.polygon([(x, y - s), (x + s * .3, y - s * .3), (x + s, y), (x + s * .3, y + s * .3), (x, y + s), (x - s * .3, y + s * .3), (x - s, y), (x - s * .3, y - s * .3)], fill=col)

WAQF = set(chr(c) for c in range(0x06D6, 0x06DD))
def tokens(text):
    """split Uthmani text into word tokens; a standalone waqf mark is glued to the previous word with a no-break space"""
    out = []
    for w in text.split(' '):
        if out and all(ch in WAQF for ch in w): out[-1] += ' ' + w
        else: out.append(w)
    return out
def ayah_mark(n): return chr(0x06DD) + str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))

def fb_mark(im, cx, cy, r):
    """Facebook mark, quiet version: thin white ring with a white 'f' inside (drawn 4x and downscaled for smooth edges)"""
    k = 4; n = 2 * r * k; m = Image.new('RGBA', (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(m)
    d.ellipse((k, k, n - 1 - k, n - 1 - k), outline=(255, 255, 255, 235), width=int(2.2 * k))
    try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(r * 1.3 * k))
    except Exception: f = ImageFont.load_default()
    d.text((n * .54, n * .56), 'f', font=f, fill=(255, 255, 255, 235), anchor='mm')
    m = m.resize((2 * r, 2 * r), Image.LANCZOS); im.alpha_composite(m, (int(cx - r), int(cy - r)))

def page_badge(d=120):
    """the page's own logo as a round medallion: circle crop, thin gold ring, soft shadow"""
    logo = Image.open(LOGO).convert('RGB'); k = 3; n = d * k
    m = Image.new('L', (n, n), 0); ImageDraw.Draw(m).ellipse((0, 0, n - 1, n - 1), fill=255); m = m.resize((d, d), Image.LANCZOS)
    im = logo.resize((d, d), Image.LANCZOS).convert('RGBA'); im.putalpha(m)
    out = Image.new('RGBA', (d + 16, d + 16), (0, 0, 0, 0)); sh = Image.new('RGBA', out.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse((4, 6, d + 12, d + 14), fill=(0, 0, 0, 120)); out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)))
    out.alpha_composite(im, (8, 8)); ImageDraw.Draw(out).ellipse((6, 6, d + 9, d + 9), outline=GDH + (255,), width=3); return out

def static_layer(surah):
    """dark gradient (top for the surah name, bottom for the text) + surah name + page name at the bottom"""
    a = np.zeros((H, W), np.uint8); ys = np.arange(H)
    # approved dimming "version 3": no overall dim, soft top + bottom gradients, plus two soft local shades:
    # an oval behind the big word (y 880) and a band behind the logo/page name (y 1790)
    g = np.clip((ys - 1300) / 620, 0, 1) * 150 + np.clip(1 - ys / 600, 0, 1) * 150
    a[:] = np.clip(g, 0, 255)[:, None].astype(np.uint8); L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); L.putalpha(Image.fromarray(a))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    sh = np.clip(1 - np.sqrt(((xx - W / 2) / 520) ** 2 + ((yy - 720) / 210) ** 2), 0, 1) ** 1.4 * 95 + np.exp(-((yy - 260) / 120) ** 2) * 90 + np.exp(-((yy - 1440) / 80) ** 2) * 120
    SH = Image.new('RGBA', (W, H), (0, 0, 0, 0)); SH.putalpha(Image.fromarray(np.clip(sh, 0, 255).astype(np.uint8))); L = Image.alpha_composite(SH, L)
    d = ImageDraw.Draw(L); f = F('ReemKufi.ttf', 46, 600); tw = wl(f, surah)
    d.text((W / 2, 250), surah, font=f, fill=GDH + (255,), anchor='mm', direction='rtl', language='ar')
    for s in (-1, 1):
        x0 = W / 2 + s * (tw / 2 + 20); d.line((x0, 254, x0 + s * 70, 254), fill=GDH + (255,), width=2); star8(d, x0 + s * 80, 254, 6, GDH + (255,))
    # page name with a small gold star on its right and the Facebook mark on its left
    fs = Q(38); pw = wl(fs, PAGE); y = 1440; r = 17; gapx = 14   # clear Naskh (Ruqaa was hard to read for تدبّر); pw = wl(fs, PAGE); y = 1440; r = 17; gapx = 14
    total = 22 + gapx + pw + gapx + 2 * r; xr = W / 2 + total / 2
    star8(d, xr - 11, y + 2, 10, GDH + (255,)); xt = xr - 22 - gapx - pw / 2
    d.text((xt, y), PAGE, font=fs, fill=CR + (255,), anchor='mm', direction='rtl', language='ar')
    cx = xt - pw / 2 - gapx - r; fb_mark(L, cx, y + 2, r)
    for s, x0 in ((1, xr + 14), (-1, cx - r - 14)): d.line((x0, y + 4, x0 + s * 56, y + 4), fill=GDH + (255,), width=2)
    # page logo medallion centred between the progress dots and the page name (approved position 4)
    if os.path.exists(LOGO): b = page_badge(92); L.alpha_composite(b, (int(xr + 80), 1442 - b.height // 2))   # approved layout 'solution 2': nothing of the page identity sits above the Quran text   # logo circle at the top, above the page name (out of Facebook's bottom UI)
    return L

BOX = (70, 1000, 1010, 1350)   # frosted glass card (x0, y0, x1, y1)
def _rmask(w, h, r=40):
    k = 3; M = Image.new('L', (w * k, h * k), 0); ImageDraw.Draw(M).rounded_rectangle((0, 0, w * k - 1, h * k - 1), r * k, fill=255)
    return M.resize((w, h), Image.LANCZOS)
_CM = {}
def glass(im):
    """frosted glass card: blur the live video under the card (quarter size), darken, rounded mask, thin white edge"""
    x0, y0, x1, y1 = BOX; w, h = x1 - x0, y1 - y0
    if 'm' not in _CM: _CM['m'] = _rmask(w, h)
    c = im.crop(BOX).convert('RGB').resize((w // 4, h // 4), Image.BILINEAR).filter(ImageFilter.GaussianBlur(6)).resize((w, h), Image.BILINEAR).convert('RGBA')
    c.alpha_composite(Image.new('RGBA', (w, h), (20, 20, 24, 110))); im.paste(c, (x0, y0), _CM['m'])
    ImageDraw.Draw(im).rounded_rectangle(BOX, 40, outline=(255, 255, 255, 90), width=2)

def text_layer(t, J, big_y=720, big=170, size=60):
    """M8 look (styles 6+7): the word being recited big and gold in the middle of the screen,
    the current page (2 lines) small inside the glass card with the same highlight, dots at the card's bottom.
    J: tokens, starts (one per token), last_end, pages = [[line_token_idx, ...], [...]], marks = {"token_idx": "۝٢١"}."""
    tok, st, pages, marks = J['tokens'], J['starts'], J['pages'], J.get('marks', {})
    last_end = J.get('last_end', st[-1] + 1)
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    # big current word (crossfade + small rise between words; the last word stays to the end)
    for i, s in enumerate(st):
        e = st[i + 1] if i + 1 < len(st) else 1e9
        a = ease((t - s) / .2) * (1 - ease((t - e) / .2))
        if a <= 0: continue
        w = tok[i] + ((' ' + marks[str(i)]) if str(i) in marks else '')
        sz = big
        while wl(Q(sz), w) > 900 and sz > 90: sz -= 10
        fb = Q(sz); y = big_y + (1 - a) * 24
        g = Image.new('RGBA', (W, 420), (0, 0, 0, 0))   # soft dark halo so the gold word reads on bright fog/sky
        ImageDraw.Draw(g).text((W / 2, 210), w, font=fb, fill=(0, 0, 0, int(170 * a)), anchor='mm', direction='rtl', language='ar', stroke_width=10)
        L.alpha_composite(g.resize((W // 4, 105)).filter(ImageFilter.GaussianBlur(5)).resize((W, 420), Image.BILINEAR), (0, int(y - 210)))
        d.text((W / 2 + 3, y + 5), w, font=fb, fill=(0, 0, 0, int(150 * a)), anchor='mm', direction='rtl', language='ar')
        d.text((W / 2, y), w, font=fb, fill=GDH + (int(255 * a),), anchor='mm', direction='rtl', language='ar')
    # page inside the card
    f = Q(size); sp = wl(f, ' '); cy = (BOX[1] + BOX[3]) / 2 - 22
    for pi, pg in enumerate(pages):
        p0 = 0.0 if pi == 0 else st[pg[0][0]] - .18; p1 = st[pages[pi + 1][0][0]] - .18 if pi + 1 < len(pages) else 1e9
        a = (ease((t - p0) / .25) if pi else 1) * (1 - ease((t - p1 + .25) / .25))
        if a <= 0: continue
        lh = size * 1.75; y = cy - lh * (len(pg) - 1) / 2 + (1 - a) * 12
        for ln in pg:
            row = []
            for i in ln:
                row.append((tok[i], i))
                if str(i) in marks: row.append((marks[str(i)], None))
            ws = [wl(f, w) for w, _ in row]; x = W / 2 + (sum(ws) + sp * (len(row) - 1)) / 2
            prev = None
            for (w, i), wd in zip(row, ws):
                if i is None: c, al = GDH, ease((t - st[prev] - .3) / .3)   # ayah marker appears only once its last word is recited
                else:
                    prev = i
                    s = st[i]; e = st[i + 1] if i + 1 < len(st) else last_end
                    on = ease((t - s) / .15); cur = on * (1 - ease((t - e) / .2))
                    c = tuple(int(a_ * (1 - cur) + b_ * cur) for a_, b_ in zip(CR, GDH)); al = .38 + .62 * on
                A = int(255 * a * al)
                d.text((x + 2, y + 3), w, font=f, fill=(0, 0, 0, int(A * .5)), anchor='rm', direction='rtl', language='ar')
                d.text((x, y), w, font=f, fill=c + (A,), anchor='rm', direction='rtl', language='ar')
                x -= wd + sp
            y += lh
    n = len(st); done = sum(t >= s for s in st); gap = min(26, 820 / max(1, n - 1)); x0 = W / 2 - (n - 1) * gap / 2; yd = BOX[3] - 38
    for i in range(n):
        d.ellipse((x0 + i * gap - 5, yd - 5, x0 + i * gap + 5, yd + 5), fill=(GDH + (255,)) if i < done else (255, 255, 255, 80))
    return L

def build_bg(clips, dur, out, fade=.5):
    """clips: [{path, src_start, start, end, cx (0..1 crop centre for landscape, default .5)}], consecutive scenes; max 3, one visual family."""
    ins, fl = [], []
    for k, c in enumerate(clips):
        seg = (c['end'] - c['start']) + (fade if k < len(clips) - 1 else 0)
        ins += ['-ss', str(c.get('src_start', 0)), '-t', str(seg + .1), '-i', c['path']]
        w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', c['path']],
                                       capture_output=True, text=True).stdout.strip().split(',')[:2])
        if w / h > 9 / 16 + .01:
            cw = int(h * 9 / 16) // 2 * 2; x = int(min(max(0, c.get('cx', .5) * w - cw / 2), w - cw)); crop = f'crop={cw}:{h}:{x}:0,'
            if cw < W: print(f'WARNING: {c["path"]} crop is only {cw}px wide (< {W}); download the 4K "large" version for sharp video')
        else: crop = ''
        fl.append(f'[{k}:v]{crop}scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p,setpts=PTS-STARTPTS[v{k}]')
    prev = 'v0'
    for k in range(1, len(clips)):
        off = clips[k]['start'] - fade / 2; nm = f'x{k}'
        fl.append(f'[{prev}][v{k}]xfade=transition=fade:duration={fade}:offset={off:.3f}[{nm}]'); prev = nm
    fl.append(f'[{prev}]trim=duration={dur},setpts=PTS-STARTPTS[v]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fl), '-map', '[v]', '-an', '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', out], check=True)

def frame(J, S, f, t, dur):
    im = Image.fromarray(f).convert('RGBA'); im.alpha_composite(S); glass(im); im.alpha_composite(text_layer(t, J))
    if t > dur - .5: im = Image.blend(im.convert('RGB'), Image.new('RGB', (W, H)), ease((t - dur + .5) / .5))
    return im.convert('RGB')

def make_cover(J, f):
    """Reel cover (Facebook thumbnail): the reel's own footage, the surah name, a short phrase of the ayah big in gold
    (J['cover_text'], exact Uthmani words taken from the tokens), and the identity row. Saved as cover.jpg and shown
    as the first J['cover_lead'] seconds of the reel so Facebook picks it as the thumbnail."""
    im = Image.fromarray(f).convert('RGBA'); im.alpha_composite(static_layer(J['surah']))
    dim = Image.new('RGBA', (W, H), (0, 0, 0, 70)); im.alpha_composite(dim)
    words = J['cover_text'].split(); sz = 130; d = ImageDraw.Draw(im)
    import itertools
    def lines_for(sz):   # balanced wrap: fewest lines that fit 900 px, cut where the longest line is shortest
        f = Q(sz); n = len(words)
        for k in range(1, min(3, n) + 1):
            best = None
            for cuts in itertools.combinations(range(1, n), k - 1):
                b = (0,) + cuts + (n,); ls = [' '.join(words[b[i]:b[i + 1]]) for i in range(k)]
                mw = max(wl(f, l) for l in ls)
                if best is None or mw < best[0]: best = (mw, ls)
            if best[0] <= 900: return best[1]
        return best[1]
    ls = lines_for(sz)
    while any(wl(Q(sz), l) > 900 for l in ls) and sz > 70: sz -= 8; ls = lines_for(sz)
    f = Q(sz); lh = sz * 1.7; y0 = 820 - lh * (len(ls) - 1) / 2
    g = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for k, l in enumerate(ls): gd.text((W / 2, y0 + k * lh), l, font=f, fill=(0, 0, 0, 200), anchor='mm', direction='rtl', language='ar', stroke_width=12)
    im.alpha_composite(g.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR))
    for k, l in enumerate(ls):
        d.text((W / 2 + 3, y0 + k * lh + 5), l, font=f, fill=(0, 0, 0, 150), anchor='mm', direction='rtl', language='ar')
        d.text((W / 2, y0 + k * lh), l, font=f, fill=GDH + (255,), anchor='mm', direction='rtl', language='ar')
    yb = y0 + (len(ls) - 1) * lh + sz * 0.95 + 30
    for sg in (-1, 1): d.line((W / 2 + sg * 40, yb, W / 2 + sg * 190, yb), fill=GDH + (255,), width=2)
    star8(d, W / 2, yb, 11, GDH + (255,))
    return im.convert('RGB')

def render(J):
    S = static_layer(J['surah']); dur = J['dur']; lead = J.get('cover_lead', 0.0) if J.get('cover_text') else 0.0
    src = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', J['bg'], '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    af = (f'adelay={int(lead * 1000)}:all=1,' if lead else '') + 'loudnorm=I=-14:TP=-1.5:LRA=7,apad'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', J['audio'], '-map', '0:v', '-map', '1:a', '-af', af, '-t', str(dur + lead),
                          '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', '-profile:v', 'high', '-level', '4.2', '-g', '60', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', J['out']], stdin=subprocess.PIPE)
    last = None; cov = None; reuse = False
    for i in range(int((dur + lead) * FPS)):
        t = i / FPS
        if t < lead:
            if cov is None:
                b = src.stdout.read(W * H * 3); last = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
                cov = make_cover(J, last); cov.save(J.get('cover_out', 'cover.jpg'), quality=95); reuse = True
            p.stdin.write(cov.tobytes()); continue
        if reuse: reuse = False   # the first frame after the cover is the one already read for it
        else:
            b = src.stdout.read(W * H * 3)
            if len(b) == W * H * 3: last = np.frombuffer(b, np.uint8).reshape(H, W, 3).copy()
        fr = frame(J, S, last, t - lead, dur)
        if cov is not None and t - lead < .25: fr = Image.blend(cov, fr.convert('RGB'), ease((t - lead) / .25))
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait(); src.stdout.close(); src.kill(); src.wait()   # bg may be longer than dur: don't wait on a blocked pipe

def check(J, times, out='/tmp/m8check.jpg'):
    S = static_layer(J['surah']); ims = []
    for t in times:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', J['bg'], '-frames:v', '1', '/tmp/_m8f.png'])
        ims.append(frame(J, S, np.array(Image.open('/tmp/_m8f.png').convert('RGB')), t, J['dur']).resize((432, 768)))
    s = Image.new('RGB', (432 * len(ims), 768))
    for i, o in enumerate(ims): s.paste(o, (i * 432, 0))
    s.save(out); return out

if __name__ == '__main__':
    import sys
    J = json.load(open(sys.argv[1]))
    if len(sys.argv) > 2 and sys.argv[2] == 'check': print(check(J, J.get('check_times', [2, J['dur'] / 2, J['dur'] - 2])))
    elif len(sys.argv) > 2 and sys.argv[2] == 'cover':
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', J['bg'], '-frames:v', '1', '/tmp/_m8c.png'])
        make_cover(J, np.array(Image.open('/tmp/_m8c.png').convert('RGB'))).save(J.get('cover_out', 'cover.jpg'), quality=95); print(J.get('cover_out', 'cover.jpg'))
    else: render(J)
