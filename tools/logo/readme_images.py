"""README images: PC-simulator screens (PPM) to assets/es-*.png, plus assets/banner.gif.
Run from the repository root:  python tools/logo/readme_images.py <folder with the .ppm files>
Get the .ppm files from tools/sim/dtl_sim.c built with -DDT_LITE_SMITH."""
import glob
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SRC = sys.argv[1]
SHOTS = {"menu": "menu", "medidor-antenas": "check_on_target", "acortar": "check_20m", "modo-ajuste": "tune",
         "grafica-roe": "chart", "smith": "smith", "resumen-hf": "hf_overview", "cables": "cable_open",
         "test-coax": "coax_result", "calibrar": "cal_open", "pieza-equivocada": "cal_wrong_part",
         "multibanda": "mband", "profi-logmag": "profi_logmag", "profi-fase": "profi_phase", "lc": "lc_view",
         "filtros-s21": "s21_dual"}

def shot(name):
    f = [p for p in glob.glob(SRC + "/*.ppm") if p.replace("\\", "/").split("/")[-1][3:-4] == name]
    assert len(f) == 1, (name, f)
    return Image.open(f[0]).convert("RGB")

IM = {k: shot(v) for k, v in SHOTS.items()}
for k, im in IM.items():
    im.save("assets/es-%s.png" % k, optimize=True)

# --- banner: title on the left, three upright screens at 1:1 on the right ---
W, H, HOLD, FADE = 1200, 420, 10, 3
AMBER, F = (255, 176, 0), "C:/Windows/Fonts/%s.ttf"
SETS = [("medidor-antenas", "filtros-s21", "menu"), ("grafica-roe", "smith", "multibanda"), ("modo-ajuste", "profi-logmag", "lc")]

def font(n, s): return ImageFont.truetype(F % n, s)

glow = Image.new("L", (W, H), 0)
ImageDraw.Draw(glow).ellipse((-120, 40, 460, 460), fill=120)
bg = Image.composite(Image.new("RGB", (W, H), (96, 62, 0)), Image.new("RGB", (W, H), (8, 12, 22)), glow.filter(ImageFilter.GaussianBlur(110)))
d = ImageDraw.Draw(bg)
d.text((36, 128), "DipStick", font=font("seguibl", 72), fill=AMBER, anchor="lm")
d.rounded_rectangle((38, 178, 224, 222), 8, fill=AMBER)
d.text((131, 199), "LITE · ES", font=font("seguibl", 28), fill=(8, 12, 22), anchor="mm")
d.text((38, 262), "Tu NanoVNA-H, en español", font=font("segoeuib", 25), fill=(240, 244, 250), anchor="lm")
d.text((38, 296), "Antenas, coaxiales y filtros", font=font("segoeui", 21), fill=(150, 162, 186), anchor="lm")
pts = [(38 + i * 3, 384 - 40 * (1 - 1 / (1 + ((i - 52) / 13) ** 2)) + 0) for i in range(105)]   # SWR dip
d.line(pts, fill=AMBER, width=3, joint="curve")
X = [390, 658, 926]
for x in X:
    d.rounded_rectangle((x - 8, 42, x + 248, 378), 14, fill=(26, 32, 46), outline=(255, 176, 0), width=2)
frames = []
for s in range(len(SETS)):
    for k in range(HOLD + FADE):
        f = bg.copy()
        for x, a, b in zip(X, SETS[s], SETS[(s + 1) % len(SETS)]):
            im = IM[a] if k < HOLD else Image.blend(IM[a], IM[b], (k - HOLD + 1) / (FADE + 1))
            f.paste(im, (x, 50))
        frames.append(f)
sheet = Image.new("RGB", (W, H * len(SETS)))
for s in range(len(SETS)):
    sheet.paste(frames[s * (HOLD + FADE)], (0, H * s))
pal = sheet.quantize(255, method=Image.MEDIANCUT)
q = [f.quantize(palette=pal, dither=Image.NONE) for f in frames]
q[0].save("assets/banner.gif", save_all=True, append_images=q[1:], duration=300, loop=0, optimize=True, disposal=1)
frames[0].save(SRC + "/banner_preview.png")
