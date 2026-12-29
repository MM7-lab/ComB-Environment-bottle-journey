"""將 art/raw/ 嘅原圖變成遊戲用嘅 art/*.webp。
用法（喺 repo 最外層）：pip install pillow numpy && python3 tools/process_art.py
plate.png  21:9 背景        -> plate.webp
items.png  4×2 洋紅底物品表 -> item-*.webp
item-<名>.png 單件替換（洋紅底）-> 只換嗰一件
hero.png   2×1 洋紅底樽仔   -> hero-ok.webp、hero-sad.webp
end-*.png  21:9 結局圖      -> end-*.webp
冇嘅檔案會跳過。"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
RAW, OUT = 'art/raw', 'art'
ITEMS = [['bottle', 'bag', 'cutlery', 'box'], ['umbrella', 'battery', 'truck', 'fire']]

def src(n):
    for e in ('png', 'jpg', 'jpeg', 'webp'):
        if os.path.exists(f'{RAW}/{n}.{e}'): return Image.open(f'{RAW}/{n}.{e}').convert('RGB')

def key(im):
    """去走 #FF00FF，連邊緣嘅粉紅反光一齊減走。"""
    a = np.asarray(im).astype(float); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    spill = np.clip(np.minimum(r, b) - g, 0, 255)
    alpha = np.clip(1 - (spill - 60) / 120, 0, 1)
    fix = np.where(alpha < 1, spill, 0)
    out = np.dstack([np.clip(r - fix, 0, 255), g, np.clip(b - fix, 0, 255), alpha * 255]).astype('uint8')
    o = Image.fromarray(out, 'RGBA'); o.putalpha(o.getchannel('A').filter(ImageFilter.MinFilter(3)))
    return o

def cut(im, box, name, size):
    c = key(im.crop(box)); bb = c.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()
    if not bb: sys.exit(f'{name}: 呢格係空嘅，請檢查原圖')
    if bb[0] < 2 or bb[1] < 2 or bb[2] > c.width - 2 or bb[3] > c.height - 2: print(f'留意 {name}: 掂到格仔邊，可能俾人裁咗')
    c = c.crop(bb); c.thumbnail((size, size), Image.LANCZOS); save(c, name)

def save(im, name):
    im.save(f'{OUT}/{name}.webp', quality=84, method=6); print(f'{name}.webp', im.size, os.path.getsize(f'{OUT}/{name}.webp') // 1024, 'KB')

def wide(name, w, ratio):
    im = src(name)
    if not im: return print('跳過', name)
    W, H = im.size
    if abs(W / H / ratio - 1) > .03: print(f'留意 {name}: 比例 {W/H:.2f}，應該係 {ratio:.2f}；會由中間裁')
    if W / H > ratio: d = int((W - H * ratio) / 2); im = im.crop((d, 0, W - d, H))
    else: d = int((H - W / ratio) / 2); im = im.crop((0, d, W, H - d))
    save(im.resize((w, round(w / ratio)), Image.LANCZOS), name)

wide('plate', 2048, 1600 / 686)
for n in ('end-win', 'end-sea', 'end-land', 'end-air', 'end-fill'): wide(n, 1200, 21 / 9)
im = src('items')
if im:
    w, h = im.width / 4, im.height / 2
    for y, row in enumerate(ITEMS):
        for x, k in enumerate(row): cut(im, tuple(int(v) for v in (x * w, y * h, (x + 1) * w, (y + 1) * h)), 'item-' + k, 384)
else: print('跳過 items')
for k in sum(ITEMS, []):  # 單件替換：art/raw/item-<名>.png 會蓋過物品表嗰格
    im = src('item-' + k)
    if im: cut(im, (0, 0, im.width, im.height), 'item-' + k, 384)
im = src('hero')
if im:
    for x, k in enumerate(('ok', 'sad')): cut(im, (int(x * im.width / 2), 0, int((x + 1) * im.width / 2), im.height), 'hero-' + k, 512)
else: print('跳過 hero')
