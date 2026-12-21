# Tall Spring clip for the left half of talk slide 2 (700 x 1080, on black so it melts into the slide).
# python3 scenes/drafts/spring-clip/make_tall.py <source 1080p mp4> <out mp4> [--stills <dir>]
# Three shots from the end of Spring's own video, nothing redrawn:
#   1. 45.9-51.8 s  the folio-crm canvas, close, the camera slides left to right (the source camera stands still there)
#   2. 54.6-59.95 s the three products after the zoom-out, laid out one above the other instead of side by side (1.3x speed)
#   3. 60.0-62.9 s  the end title, text side only
# The light canvas is turned dark (lightness inverted, hue kept), so the canvas grey becomes pure black.
import subprocess, sys, os
import numpy as np
from PIL import Image, ImageFilter

SRC, OUT = sys.argv[1], sys.argv[2]
STILLS = sys.argv[sys.argv.index('--stills') + 1] if '--stills' in sys.argv else None
FF = os.path.expanduser('~/Library/Python/3.14/lib/python/site-packages/imageio_ffmpeg/binaries/ffmpeg-macos-aarch64-v7.1')
W, H, FPS, T0 = 700, 1080, 30, 45.9
LUMA = np.array([.2126, .7152, .0722])
BG = (239, 238, 235)

def smooth(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

def dark(rgb):
    """uint8 HxWx3 (light UI) -> uint8 on black. Canvas grey -> 0, white cards -> a faint panel, dark text -> light, colours keep their hue."""
    a = rgb.astype(np.float32); lum = a @ LUMA
    inv = np.clip((220 - lum) / 220., 0, 1) ** .66 * 255         # everything darker than the canvas, inverted (the canvas has a fine texture, 226 to 249: all of it goes to black)
    inv = inv * smooth(inv, 6, 22)                                # the faint dot grid of the canvas: gone
    soft = np.asarray(Image.fromarray(np.clip(lum, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2))).astype(np.float32)
    panel = smooth(soft, 246, 252) * 32                           # judged on a blurred copy, so the texture's light specks do not light up                            # cards are lighter than the canvas: keep them as a faint panel
    new = np.maximum(inv, panel)
    out = new[..., None] + (a - lum[..., None]) * 1.05
    keep = smooth(a.max(axis=2) - a.min(axis=2), 50, 110) * smooth(lum, 130, 180)   # light and colourful (the agents' faces): leave as they are
    keep = np.asarray(Image.fromarray((keep * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.6))).astype(np.float32) / 255.
    keep = smooth(keep, .62, .9)                                  # only whole blobs, not the thin light edge of the letters on a tag
    out = out * (1 - keep[..., None]) + a * keep[..., None]
    return np.clip(out, 0, 255).astype(np.uint8)

def feather(img, left=0, right=0, top=0, bottom=0):
    a = np.asarray(img).astype(np.float32); h, w = a.shape[:2]
    mx = np.ones(w, np.float32); my = np.ones(h, np.float32)
    if left: mx[:left] = np.linspace(0, 1, left)
    if right: mx[-right:] = np.linspace(1, 0, right)
    if top: my[:top] = np.linspace(0, 1, top)
    if bottom: my[-bottom:] = np.linspace(1, 0, bottom)
    return Image.fromarray((a * mx[None, :, None] * my[:, None, None]).astype(np.uint8))

def ease(t): return t * t * (3 - 2 * t)
SHARP = ImageFilter.UnsharpMask(radius=1.3, percent=55, threshold=2)

# ── shot 1: close on the canvas, sliding right ──
S1 = (45.9, 51.8); N1 = int(round((S1[1] - S1[0]) * FPS))
Y0, Y1 = 105, 965; VW = (Y1 - Y0) * W / H; X_FROM, X_TO = 372., 1090.
def shot1(fr, j):
    fr = fr.copy(); fr[90:180, 1575:1800] = BG                    # the avatars pill in the corner: paint it out, it would be cut in half
    x = X_FROM + (X_TO - X_FROM) * ease(min(1., max(0., (j / (N1 - 1.) - .16) / .84)))   # stands still for the first second, so the canvas title is read
    x0 = int(np.floor(x)) - 2; d = dark(fr[Y0 - 2:Y1 + 2, x0:x0 + int(VW) + 6])
    im = Image.fromarray(d).resize((W, H), Image.LANCZOS, box=(x - x0, 2, x - x0 + VW, 2 + (Y1 - Y0)))
    return np.asarray(im.filter(SHARP))

# ── shot 2: the three products, stacked ──
S2 = (54.6, 59.95); SPEED = 1.3; N2 = int((S2[1] - S2[0]) * FPS / SPEED)
K = .86
A_BOX = (195, 232, 1010, 892); B_BOX = (1000, 292, 1730, 842)
def shot2(fr):
    fr = fr.copy(); fr[694:736, 1000:1066] = BG; fr[694:736, 1066:1104] = 253   # a status line from the product on the left runs over the gap: in the lower block it would show cut in half
    out = Image.new('RGB', (W, H), (0, 0, 0)); y = 22
    for box, fe in ((A_BOX, dict(right=34)), (B_BOX, dict(left=16))):
        d = Image.fromarray(dark(fr[box[1]:box[3], box[0]:box[2]]))
        d = d.resize((int(round(d.width * K)), int(round(d.height * K))), Image.LANCZOS)
        out.paste(feather(d, **fe), (0, y)); y += d.height + 10
    return np.asarray(out)

# ── shot 3: the end title, text side ──
S3 = (60.0, 62.9); N3 = int(round((S3[1] - S3[0]) * FPS))
C_BOX = (80, 90, 1010, 710)
def shot3(fr):
    a = fr[C_BOX[1]:C_BOX[3], C_BOX[0]:C_BOX[2]].astype(np.float32)
    a = np.clip((a - 12) * (255 / 243.), 0, 255).astype(np.uint8)        # the card's near-black -> black
    im = Image.fromarray(a); im = im.resize((W, int(round(im.height * W / im.width))), Image.LANCZOS)
    out = Image.new('RGB', (W, H), (0, 0, 0)); out.paste(im, (0, (H - im.height) // 2 - 20))
    return np.asarray(out)

idx = lambda t: int(round((t - T0) * FPS))
want1 = {idx(S1[0]) + j: j for j in range(N1)}
want2 = {}
for j in range(N2): want2.setdefault(idx(S2[0]) + int(round(j * SPEED)), []).append(j)
want3 = {idx(S3[0]) + j: j for j in range(N3)}
A, B, C = [None] * N1, [None] * N2, [None] * N3

p = subprocess.Popen([FF, '-nostdin', '-loglevel', 'error', '-ss', str(T0), '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
n = 0; last = max(want3)
while n <= last:
    buf = p.stdout.read(1920 * 1080 * 3)
    if len(buf) < 1920 * 1080 * 3: break
    if n in want1 or n in want2 or n in want3:
        fr = np.frombuffer(buf, np.uint8).reshape(1080, 1920, 3)
        if n in want1: A[want1[n]] = shot1(fr, want1[n])
        if n in want2:
            f2 = shot2(fr)
            for j in want2[n]: B[j] = f2
        if n in want3: C[want3[n]] = shot3(fr)
    n += 1
p.kill()
for name, L in (('1', A), ('2', B), ('3', C)):
    miss = [k for k, f in enumerate(L) if f is None]
    if miss: print('shot', name, 'frames missing:', len(miss)); L[:] = [f for f in L if f is not None]

# join with short dissolves, a short fade in at the start and out at the end
X = 12
def join(P, Q):
    out = P[:-X]
    for k in range(X):
        t = ease((k + 1) / (X + 1.)); out.append((P[len(P) - X + k].astype(np.float32) * (1 - t) + Q[k].astype(np.float32) * t).astype(np.uint8))
    return out + Q[X:]
F = join(join(A, B), C)
for k in range(8): F[k] = (F[k].astype(np.float32) * ease((k + 1) / 9.)).astype(np.uint8)
for k in range(10): F[-1 - k] = (F[-1 - k].astype(np.float32) * ease((k + 1) / 11.)).astype(np.uint8)
print('frames', len(F), 'seconds', round(len(F) / FPS, 2), '| shots', len(A), len(B), len(C))

if STILLS:
    os.makedirs(STILLS, exist_ok=True)
    for name, k in (('a-start', 20), ('a-mid', len(A) // 2), ('a-end', len(A) - X - 4), ('b', len(A) - X + len(B) // 2), ('c', len(F) - 30)):
        Image.fromarray(F[k]).save(os.path.join(STILLS, name + '.png'))

e = subprocess.Popen([FF, '-nostdin', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                      '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
                      '-c:v', 'libx264', '-crf', '15', '-preset', 'slow', '-movflags', '+faststart', '-an', OUT], stdin=subprocess.PIPE)
for f in F: e.stdin.write(f.tobytes())
e.stdin.close(); e.wait(); print('wrote', OUT, os.path.getsize(OUT))
