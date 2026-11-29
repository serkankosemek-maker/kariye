"""Mozaik taşı (tessera): her piksel hafifçe dönmüş, kenarları düzensiz, boyutu değişen bir taş olarak çizilir.
Rastgelelik tohuma (seed) bağlıdır; aynı harf ve aynı döşeme her derlemede birebir aynı çıkar."""
import math, random
from build import PX


def tessera(pen, px, seed, rot=12.0, size=(0.78, 0.90), jitter=0.06, corner=0.07):
    for (x, y) in px:
        rng = random.Random(f'{seed}:{x}:{y}')
        s = PX * rng.uniform(*size) / 2
        cx = (x + 0.5) * PX + rng.uniform(-jitter, jitter) * PX
        cy = (y + 0.5) * PX + rng.uniform(-jitter, jitter) * PX
        a = math.radians(rng.uniform(-rot, rot))
        pts = []
        for (ux, uy) in [(-1, -1), (-1, 1), (1, 1), (1, -1)]:   # saat yönünde (y yukarı)
            dx = ux * s + rng.uniform(-corner, corner) * PX
            dy = uy * s + rng.uniform(-corner, corner) * PX
            pts.append((round(cx + dx * math.cos(a) - dy * math.sin(a)), round(cy + dx * math.sin(a) + dy * math.cos(a))))
        area = sum(pts[i][0] * pts[(i + 1) % 4][1] - pts[(i + 1) % 4][0] * pts[i][1] for i in range(4))
        if area > 0: pts.reverse()                                # TrueType dış kontur saat yönünde
        pen.moveTo(pts[0]); [pen.lineTo(p) for p in pts[1:]]; pen.closePath()
