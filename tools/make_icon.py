"""Generuje assets/icon.ico (16–256 px) i assets/icon.png. Uruchom: python tools/make_icon.py"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FONTS = [
    "/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf",
    "C:/Windows/Fonts/segoeuib.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def font(size: int) -> ImageFont.FreeTypeFont:
    for f in FONTS:
        if Path(f).exists():
            return ImageFont.truetype(f, size)
    return ImageFont.load_default()


def draw(size: int = 1024) -> Image.Image:
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    # tło: fioletowy gradient Midnight w zaokrąglonym kwadracie
    grad = Image.new("RGBA", (size, size))
    gd = ImageDraw.Draw(grad)
    top, bottom = (124, 92, 255), (64, 38, 170)
    for y in range(size):
        t = y / (size - 1)
        gd.line([(0, y), (size, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(top, bottom)) + (255,))
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius=int(size * 0.22), fill=255)
    img.paste(grad, (0, 0), mask)
    d = ImageDraw.Draw(img)
    # karta
    cw, ch = int(size * 0.52), int(size * 0.68)
    x0, y0 = (size - cw) // 2, int(size * 0.15)
    d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=int(size * 0.07), fill=(250, 250, 255, 255))
    f = font(int(size * 0.36))
    d.text((size / 2, y0 + ch / 2), "21", font=f, fill=(48, 26, 140, 255), anchor="mm")
    # żeton
    r = int(size * 0.13)
    cx, cy = x0 + cw, y0 + ch
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(25, 158, 112, 255), outline=(250, 250, 255, 255),
              width=max(2, size // 64))
    return img


def main() -> None:
    out = ROOT / "assets"
    out.mkdir(exist_ok=True)
    big = draw()
    big.resize((256, 256), Image.LANCZOS).save(out / "icon.png")
    big.save(out / "icon.ico", sizes=[(s, s) for s in (16, 24, 32, 48, 64, 128, 256)])
    print("zapisano", out / "icon.ico")


if __name__ == "__main__":
    main()
