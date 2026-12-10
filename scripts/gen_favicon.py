#!/usr/bin/env python3
"""生成品牌 favicon 套件 + OG 分享卡片（Architectural Schematic 设计语言）。
用法: python3 scripts/gen_favicon.py
"""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(__file__), '..', 'static')
FONT_BOLD = '/usr/share/fonts/google-noto-cjk/NotoSansCJK-Bold.ttc'
FONT_MED = '/usr/share/fonts/google-noto-cjk/NotoSansCJK-Medium.ttc'
# ttc index: 2 = Noto Sans CJK SC, 5 = Noto Sans Mono CJK
IDX_SC, IDX_MONO = 2, 5

ACCENT = (91, 155, 213, 255)    # #5B9BD5
DRAFTING = (74, 144, 226, 255)  # #4A90E2
PAPER = (249, 249, 249, 255)    # #F9F9F9
WHITE = (252, 252, 252, 255)    # #FCFCFC
INK = (34, 34, 34, 255)         # #222222
PENCIL = (128, 128, 128, 255)   # #808080

CHAR = '苏'  # 品牌首字


def rounded_rect(d, box, r, fill=None, outline=None, width=1):
    x0, y0, x1, y1 = box
    d.rectangle([x0 + r, y0, x1 - r, y1], fill=fill, outline=outline, width=width)
    d.rectangle([x0, y0 + r, x1, y1 - r], fill=fill, outline=outline, width=width)
    d.pieslice([x0, y0, x0 + 2 * r, y0 + 2 * r], 180, 270, fill=fill, outline=outline, width=width)
    d.pieslice([x1 - 2 * r, y0, x1, y0 + 2 * r], 270, 360, fill=fill, outline=outline, width=width)
    d.pieslice([x1 - 2 * r, y1 - 2 * r, x1, y1], 0, 90, fill=fill, outline=outline, width=width)
    d.pieslice([x0, y1 - 2 * r, x0 + 2 * r, y1], 90, 180, fill=fill, outline=outline, width=width)


def draw_char(d, cx, cy, size, char=CHAR, fill=WHITE, idx=IDX_SC, fontfile=FONT_BOLD):
    font = ImageFont.truetype(fontfile, size, index=idx)
    w, h = font.getsize(char)
    d.text((cx - w / 2, cy - h / 2), char, font=font, fill=fill)


def draw_text(d, xy, text, size, fill=INK, idx=IDX_SC, fontfile=FONT_BOLD, spacing=0):
    """支持 letter-spacing 的小工具（mono 标签用）"""
    font = ImageFont.truetype(fontfile, size, index=idx)
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += font.getsize(ch)[0] + spacing


def make_icon(size):
    """品牌标记：accent 蓝圆角方块（8px 基准圆角）+ 白色「苏」"""
    s = 4
    S = size * s
    img = Image.new('RGBA', (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    r = int(S * 0.22)  # 视觉上≈8px@36
    rounded_rect(d, (0, 0, S - 1, S - 1), r, fill=ACCENT)
    draw_char(d, S / 2, S * 0.52, int(S * 0.54))
    return img.resize((size, size), Image.LANCZOS)


def make_og():
    """1200x630 —— 建筑图纸风：纸白底、细线、尺寸标注、mono 标签"""
    W, H = 1200, 630
    img = Image.new('RGB', (W, H), PAPER[:3])
    d = ImageDraw.Draw(img)

    # 四角裁切标记（crop marks）
    for cx, cy, sx, sy in ((40, 40, 1, 1), (W - 40, 40, -1, 1),
                           (40, H - 40, 1, -1), (W - 40, H - 40, -1, -1)):
        d.line([cx, cy, cx + 22 * sx, cy], fill=PENCIL[:3], width=1)
        d.line([cx, cy, cx, cy + 22 * sy], fill=PENCIL[:3], width=1)

    # 右侧示意图：虚线内框 + 三个节点
    d.rectangle([700, 130, 1110, 500], outline=PENCIL[:3], width=1)
    d.rectangle([736, 166, 1074, 464], outline=ACCENT[:3], width=1)
    for i, (x, label) in enumerate(((770, '01'), (880, '02'), (990, '03'))):
        d.rectangle([x, 260, x + 76, 336], fill=(232, 241, 250), outline=ACCENT[:3], width=1)
        draw_text(d, (x + 24, 282), label, 22, fill=DRAFTING[:3], idx=IDX_MONO, fontfile=FONT_BOLD)
        if i < 2:
            d.line([x + 76, 298, x + 110, 298], fill=DRAFTING[:3], width=1)
    draw_text(d, (770, 366), 'LEARN / BUILD / GROW', 13, fill=PENCIL[:3], idx=IDX_MONO, fontfile=FONT_BOLD, spacing=2)

    # 顶部尺寸标注线
    d.line([700, 100, 1110, 100], fill=PENCIL[:3], width=1)
    for x in (700, 1110):
        d.line([x, 94, x, 106], fill=PENCIL[:3], width=1)
    draw_text(d, (838, 72), 'FIG. 01', 14, fill=PENCIL[:3], idx=IDX_MONO, fontfile=FONT_BOLD, spacing=3)

    # 左侧品牌与标题
    rounded_rect(d, (80, 120, 168, 208), 18, fill=ACCENT[:3])
    draw_char(d, 124, 168, 52)

    draw_text(d, (80, 268), '苏大夜校 AI 能力拓展', 58, fill=INK[:3])
    draw_text(d, (82, 366), '从理解 AI 到用 AI 解决真实问题', 26, fill=PENCIL[:3], fontfile=FONT_MED)

    # 底部标注行
    d.line([80, 500, 620, 500], fill=ACCENT[:3], width=2)
    draw_text(d, (82, 522), 'DWG. SUDA-AI / SCALE 1:1 / 2026', 14, fill=PENCIL[:3], idx=IDX_MONO, fontfile=FONT_BOLD, spacing=2)
    return img


def main():
    os.makedirs(OUT, exist_ok=True)
    for size, name in [(16, 'favicon-16x16.png'), (32, 'favicon-32x32.png'),
                       (48, 'favicon-48x48.png'), (180, 'apple-touch-icon.png'),
                       (192, 'favicon-192x192.png'), (512, 'favicon-512x512.png')]:
        make_icon(size).save(os.path.join(OUT, name))
        print('ok', name)
    make_icon(48).save(os.path.join(OUT, 'favicon.ico'),
                       sizes=[(16, 16), (32, 32), (48, 48)])
    print('ok favicon.ico')
    make_og().save(os.path.join(OUT, 'og-image.png'))
    print('ok og-image.png')


if __name__ == '__main__':
    main()
