#!/usr/bin/env python3
"""Generate campus-theme icons and social card. Run: uv run --with pillow scripts/gen_favicon.py"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parent.parent / 'static'
RED = '#852c3b'
PAPER = '#f8f6f1'
INK = '#292824'


def font(size, chinese=False):
    paths = ([
        '/System/Library/Fonts/Supplemental/Songti.ttc',
        '/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc',
        '/usr/share/fonts/google-noto-cjk/NotoSansCJK-Regular.ttc',
    ] if chinese else [
        '/System/Library/Fonts/Supplemental/Georgia.ttf',
        '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf',
    ])
    for path in paths:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    raise RuntimeError('Install a Chinese serif font and a Latin serif font, then update font paths.')


def main():
    icon = Image.new('RGBA', (512, 512), RED)
    draw = ImageDraw.Draw(icon)
    draw.ellipse((36, 36, 476, 476), outline=PAPER, width=7)
    draw.text((256, 266), 'AI', font=font(218), fill=PAPER, anchor='mm')
    for size in (16, 32, 48, 192, 512):
        icon.resize((size, size), Image.Resampling.LANCZOS).save(OUT / f'favicon-{size}x{size}.png')
    icon.resize((180, 180), Image.Resampling.LANCZOS).save(OUT / 'apple-touch-icon.png')
    icon.save(OUT / 'favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)])
    (OUT / 'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#852c3b"/><circle cx="32" cy="32" r="27" fill="none" stroke="#f8f6f1"/><text x="32" y="42" text-anchor="middle" font-family="Georgia,serif" font-size="30" fill="#f8f6f1">AI</text></svg>\n')
    card = Image.new('RGB', (1200, 630), PAPER)
    d = ImageDraw.Draw(card)
    d.rectangle((0, 0, 1200, 12), fill=RED)
    d.text((70, 66), '苏大夜校 / AI 能力拓展', font=font(31, True), fill=RED)
    d.text((70, 198), '从认识 AI，', font=font(76, True), fill=INK)
    d.text((70, 300), '到亲手创造。', font=font(76, True), fill=RED)
    d.line((70, 490, 1130, 490), fill='#d8d1c5', width=2)
    d.text((70, 535), '七门课程，四个学习阶段。', font=font(28, True), fill=INK)
    d.text((1130, 535), 'LEARN. BUILD. GROW.', font=font(20), fill=RED, anchor='ra')
    card.save(OUT / 'og-image.png')


if __name__ == '__main__':
    main()
