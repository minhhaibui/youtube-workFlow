import sys, numpy as np
from PIL import Image, ImageFilter
out = sys.argv[1]; W, H = 3840, 2160
def smooth(rng, cell, amp):
    a = rng.normal(0, 1, (H // cell + 2, W // cell + 2))
    im = Image.fromarray(((a - a.min()) / (a.max() - a.min()) * 255).astype("uint8")).resize((W, H), Image.BICUBIC)
    x = np.asarray(im, dtype="float32") / 255 - 0.5
    return x / np.abs(x).max() * amp
base = np.random.default_rng(7)
bx, by = smooth(base, 80, 9.0), smooth(base, 80, 9.0)      # phần lệch cố định (dáng nét)
for i in range(4):                                          # phần "sôi" đổi theo khung
    r = np.random.default_rng(100 + i)
    for name, b in (("x", bx), ("y", by)):
        d = b + smooth(r, 26, 4.5)
        Image.fromarray(np.clip(128 + d, 0, 255).astype("uint8")).save(f"{out}/{name}map{i}.png")
rng = np.random.default_rng(3)
fine = rng.normal(0, 1, (H, W)).astype("float32")
fibre = np.asarray(Image.fromarray((rng.random((H, W // 8)) * 255).astype("uint8")).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.5)), dtype="float32") / 255 - 0.5
blot = smooth(rng, 300, 1.0) + smooth(rng, 110, 0.6) + smooth(rng, 40, 0.3)
p = 228 + fine * 9 + fibre * 30 + blot * 22
paper = np.stack([np.clip(p + 8, 0, 255), np.clip(p + 1, 0, 255), np.clip(p - 16, 0, 255)], -1).astype("uint8")
Image.fromarray(paper).filter(ImageFilter.GaussianBlur(0.7)).save(f"{out}/paper.png")
