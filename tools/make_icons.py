# 빌드할 때 앱 아이콘 생성 (Pillow 필요)
from PIL import Image, ImageDraw
def icon(n, path):
    S = n * 4
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([S*.06, S*.06, S*.94, S*.94], radius=S*.2, fill=(18, 18, 18, 255))
    d.rounded_rectangle([S*.30, S*.30, S*.80, S*.80], radius=S*.05, fill=(227, 18, 11, 255))
    d.rounded_rectangle([S*.22, S*.22, S*.72, S*.72], radius=S*.05, fill=(245, 197, 24, 255))
    for i, y in enumerate((.36, .46, .56)):
        d.rounded_rectangle([S*.30, S*y, S*(.64 if i < 2 else .52), S*(y+.035)], radius=S*.017, fill=(18, 18, 18, 200))
    im.resize((n, n), Image.LANCZOS).save(path)
icon(1024, 'app-icon.png')
icon(192, 'web/icon-192.png')
icon(512, 'web/icon-512.png')
