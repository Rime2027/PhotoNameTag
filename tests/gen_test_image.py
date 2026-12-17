# -*- coding: utf-8 -*-
"""生成最初的演示测试图（8 人简笔合影），保存到 tests/。"""
import os
import random
from PIL import Image, ImageDraw

W, H = 1600, 1000
img = Image.new('RGB', (W, H), (210, 224, 238))
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(200 - 40 * t), int(218 - 30 * t), int(238 - 20 * t)))
d.rectangle([0, H - 180, W, H], fill=(170, 190, 160))
random.seed(7)
xs = [150, 330, 510, 690, 870, 1050, 1230, 1410]
for i, x in enumerate(xs):
    y = H - 220
    skin = (235, 200, 170)
    cloth = [(80, 120, 200), (200, 90, 90), (90, 170, 110), (220, 170, 70),
             (150, 100, 190), (60, 170, 190), (210, 120, 160), (100, 140, 90)][i]
    r = 52
    d.rounded_rectangle([x - 60, y - 120, x + 60, y + 120], radius=40, fill=cloth)
    d.ellipse([x - r, y - 230, x + r, y - 230 + 2 * r], fill=skin)
    d.ellipse([x - r, y - 238, x + r, y - 238 + 2 * r - 20], fill=(60, 45, 35))
    d.ellipse([x - 22, y - 160, x - 10, y - 148], fill=(40, 30, 25))
    d.ellipse([x + 10, y - 160, x + 22, y - 148], fill=(40, 30, 25))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tests', '测试图.png')
img.save(out)
print('saved', out)
