"""Link-preview pictures (1200x630) and icons for the Shotpath download pages.

Usage: python3 make_share_images.py <site repo> <AppIcon-1024.png>
Writes assets/shotpath/og-<lang>.jpg, icon-180.png, icon-48.png in the site repo.
"""
import glob
import sys
from PIL import Image, ImageDraw, ImageFont

site, icon_path = sys.argv[1], sys.argv[2]
out = f"{site}/assets/shotpath"
W, H = 1200, 630
BG, RED, WHITE, MUTED = (11, 11, 12), (224, 57, 45), (250, 250, 250), (161, 161, 170)

fonts = "/System/Library/Fonts"
hiragino = sorted(glob.glob(f"{fonts}/*W7.ttc")) or sorted(glob.glob(f"{fonts}/*W6.ttc"))
FACES = {
    # (file, index of a bold face in the collection)
    "ko": (f"{fonts}/AppleSDGothicNeo.ttc", 6),
    "en": (f"{fonts}/HelveticaNeue.ttc", 1),
    "ja": (hiragino[0] if hiragino else f"{fonts}/Hiragino Sans GB.ttc", 0),
    "zh-hans": (f"{fonts}/Hiragino Sans GB.ttc", 2),
}
TEXTS = {
    "ko": (["골프 스윙 영상에", "샷 트레이서를"], "Shotpath 샷패스"),
    "en": (["A shot tracer on", "every golf swing video"], "Shotpath"),
    "ja": (["スイング動画に", "ショットトレーサーを"], "Shotpath ショットパス"),
    "zh-hans": (["为每段挥杆视频", "画上击球轨迹"], "Shotpath"),
}


def rounded(image, radius):
    mask = Image.new("L", image.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, *image.size], radius, fill=255)
    image = image.convert("RGBA")
    image.putalpha(mask)
    return image


def face(lang, size):
    path, index = FACES[lang]
    try:
        return ImageFont.truetype(path, size, index=index)
    except OSError:
        return ImageFont.truetype(path, size, index=0)


icon = Image.open(icon_path).convert("RGB")
for size in (180, 48):
    icon.resize((size, size), Image.LANCZOS).save(f"{out}/icon-{size}.png", optimize=True)

for lang, (lines, name) in TEXTS.items():
    card = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(card)

    # The screenshot on the right, taller than the card and cut at its bottom edge.
    shot = Image.open(f"{out}/{lang}-1.jpg").convert("RGB")
    shot_w = 330
    shot = shot.resize((shot_w, round(shot.height * shot_w / shot.width)), Image.LANCZOS)
    shot = rounded(shot, 36)
    card.paste(shot, (W - shot_w - 80, 70), shot)

    left = 80
    mark = rounded(icon.resize((112, 112), Image.LANCZOS), 25)
    card.paste(mark, (left, 96), mark)
    draw.text((left + 136, 152), name, font=face(lang, 44), fill=RED, anchor="lm")

    # The headline as large as its longest line allows in the space left of the screenshot.
    room = W - shot_w - 80 - 60 - left
    size = 76
    while max(draw.textlength(line, font=face(lang, size)) for line in lines) > room:
        size -= 2
    y = 270
    for line in lines:
        draw.text((left, y), line, font=face(lang, size), fill=WHITE)
        y += round(size * 1.28)
    draw.text((left, H - 96), "iPhone · Android", font=face("en", 32), fill=MUTED)

    card.save(f"{out}/og-{lang}.jpg", quality=88, optimize=True)
    print(lang, size, FACES[lang][0].split("/")[-1])
