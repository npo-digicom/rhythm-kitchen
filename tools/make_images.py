# -*- coding: utf-8 -*-
"""
images/original/ の大きな元の絵から、ゲームで使う軽い画像(WebP)を作ります。
  使い方(リズムキッチンのフォルダで):  python3 tools/make_images.py
  ・まわりの透明な余白を切り落とし、用途に合わせた大きさに縮めます
  ・できた画像は images/ に「同じ名前.webp」で保存されます
  ・背景は images/original/background.jpg から images/background.webp を作ります
  ・Pillow が必要です(pip3 install pillow)
  ・元の絵(images/original)は書きかえません

大きさの決め方(くわしくは report_images.md):
  iPhone で表示されるいちばん大きな幅(CSS の px)× 約3(iPhone の画面のきめ細かさ)
  ただし大きな絵は × 約2.5 にして、軽さとのバランスをとっています。
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'images' / 'original'
DST = ROOT / 'images'

# 名前の始まり → いちばん長い辺のピクセル数
#   (かっこの中は、iPhone で表示されるいちばん大きな幅)
SIZES = {
    'ing_': 320,      # 食材   (約110px。物語の中では約135px)
    'amones_': 400,   # アモネス君(約135px)
    'petros_': 600,   # ペトロス君(約230px)
    'dish_': 600,     # 料理   (約210px)
    'vessel_': 840,   # 器    (約340px)
}

QUALITY = 78         # 色の画質(0〜100。大きいほどきれいで重い)
ALPHA_QUALITY = 80   # 透明な部分のふちの画質
BG_QUALITY = 75      # 背景の画質


def size_for(name):
    for k, v in SIZES.items():
        if name.startswith(k):
            return v
    return 480


def main():
    for src in sorted(SRC.glob('*.png')):
        im = Image.open(src).convert('RGBA')
        box = im.getchannel('A').point(lambda a: 255 if a > 8 else 0).getbbox()
        if box:
            pad = 6
            box = (max(0, box[0] - pad), max(0, box[1] - pad),
                   min(im.width, box[2] + pad), min(im.height, box[3] + pad))
            im = im.crop(box)
        im.thumbnail((size_for(src.stem),) * 2, Image.LANCZOS)
        out = DST / (src.stem + '.webp')
        im.save(out, 'WEBP', quality=QUALITY, alpha_quality=ALPHA_QUALITY, method=6)
        print(f'{src.name:28s} → {out.name:28s} {im.width}x{im.height} {out.stat().st_size // 1024}KB')

    bg = SRC / 'background.jpg'
    if bg.exists():
        im = Image.open(bg).convert('RGB')
        out = DST / 'background.webp'
        im.save(out, 'WEBP', quality=BG_QUALITY, method=6)
        print(f'{bg.name:28s} → {out.name:28s} {im.width}x{im.height} {out.stat().st_size // 1024}KB')


if __name__ == '__main__':
    main()
