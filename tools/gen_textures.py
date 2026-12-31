"""Generate textures for the Bone Appétit mod
Run from the workspace root:  uv run --with pillow python tools/gen_textures.py
"""
import os
import random
import pathlib

from PIL import Image, ImageDraw, ImageFont


MOD = pathlib.Path(__file__).absolute().parent.parent / "BoneAppetit"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

BONE = (242, 234, 216, 255)
BONE_OUTLINE = (201, 191, 168, 255)
POWDER = (217, 201, 168, 255)
POWDER_DARK = (184, 166, 127, 255)


def make_bone(length, width, color=BONE, outline=BONE_OUTLINE):
    """Horizontal bone sprite on a transparent canvas."""
    pad = int(width * 1.6)
    w = length + 2 * pad
    h = int(width * 3.4) + 2 * pad
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cy = h // 2
    x0, x1 = pad, pad + length
    d.rounded_rectangle(
        [x0, cy - width // 2, x1, cy + width // 2],
        radius=width // 2, fill=color, outline=outline, width=2,
    )
    r = width * 0.72
    for ex in (x0, x1):
        for dy in (-width * 0.62, width * 0.62):
            d.ellipse([ex - r, cy + dy - r, ex + r, cy + dy + r],
                      fill=color, outline=outline, width=2)
    return img


def paste_rotated(base, sprite, center, angle):
    rot = sprite.rotate(angle, expand=True, resample=Image.BICUBIC)
    x = int(center[0] - rot.width / 2)
    y = int(center[1] - rot.height / 2)
    base.alpha_composite(rot, (x, y))


def gen_item():
    """64x64 bonemeal item: powder mound with two little bones on top."""
    random.seed(7)
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse([10, 34, 54, 58], fill=POWDER, outline=POWDER_DARK, width=2)
    d.ellipse([16, 30, 48, 48], fill=(228, 214, 184, 255))
    for _ in range(26):
        x = random.randint(14, 50)
        y = random.randint(36, 54)
        r = random.choice((1, 1, 2))
        d.ellipse([x - r, y - r, x + r, y + r], fill=POWDER_DARK)
    b1 = make_bone(26, 6)
    b2 = make_bone(22, 5)
    paste_rotated(img, b1, (32, 30), -18)
    paste_rotated(img, b2, (34, 36), 24)
    img.save(f"{MOD}/Textures/Things/Item/Bonemeal.png")
    print("item texture written")


def gen_mulch():
    """128x128 top-down mulch patch: dark enriched soil + bone fragments."""
    random.seed(11)
    img = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    browns = [(74, 55, 40, 255), (90, 69, 50, 255), (61, 47, 34, 255), (82, 62, 44, 255)]
    for _ in range(40):
        cx = random.randint(28, 100)
        cy = random.randint(28, 100)
        rx = random.randint(14, 30)
        ry = random.randint(12, 26)
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=random.choice(browns))
    for _ in range(90):
        x = random.randint(20, 108)
        y = random.randint(20, 108)
        r = random.choice((1, 1, 2))
        d.ellipse([x - r, y - r, x + r, y + r], fill=POWDER)
    for _ in range(9):
        frag = make_bone(random.randint(8, 16), random.randint(3, 5))
        paste_rotated(img, frag,
                      (random.randint(30, 98), random.randint(30, 98)),
                      random.uniform(0, 180))
    img.save(f"{MOD}/Textures/Things/Building/BonemealMulch.png")
    print("mulch texture written")


def gen_preview():
    """640x360 mod-list preview: bone -> sprout, with title."""
    W, H = 640, 360
    img = Image.new("RGBA", (W, H), (36, 28, 20, 255))
    d = ImageDraw.Draw(img)
    for i, alpha in enumerate((10, 14, 18)):
        d.ellipse([-120 - i * 40, -80 - i * 30, W + 120 + i * 40, H + 80 + i * 30],
                  outline=(70, 56, 40, alpha), width=6)
    title_font = ImageFont.truetype(FONT_BOLD, 56)
    sub_font = ImageFont.truetype(FONT_REG, 24)
    small_font = ImageFont.truetype(FONT_REG, 20)
    title = "BONE APPÉTIT"
    tw = d.textlength(title, font=title_font)
    d.text(((W - tw) / 2, 34), title, font=title_font, fill=(240, 230, 210, 255))
    sub = "skeletons in, dinner out"
    sw = d.textlength(sub, font=sub_font)
    d.text(((W - sw) / 2, 104), sub, font=sub_font, fill=(184, 166, 127, 255))
    bone = make_bone(150, 26)
    paste_rotated(img, bone, (185, 225), -24)
    y = 225
    for x in range(285, 425, 22):
        d.line([x, y, x + 12, y], fill=(217, 201, 168, 255), width=4)
    d.polygon([(425, y - 10), (425, y + 10), (443, y)], fill=(217, 201, 168, 255))
    stem_x, stem_top, stem_bottom = 500, 185, 265
    d.rounded_rectangle([stem_x - 4, stem_top, stem_x + 4, stem_bottom],
                        radius=4, fill=(90, 143, 79, 255))
    leaf = Image.new("RGBA", (60, 34), (0, 0, 0, 0))
    ld = ImageDraw.Draw(leaf)
    ld.ellipse([2, 4, 58, 30], fill=(127, 176, 105, 255),
               outline=(90, 143, 79, 255), width=2)
    paste_rotated(img, leaf, (stem_x - 26, stem_top + 14), 28)
    paste_rotated(img, leaf, (stem_x + 26, stem_top + 14), -28)
    d.ellipse([stem_x - 9, stem_top - 12, stem_x + 9, stem_top + 6],
              fill=(127, 176, 105, 255), outline=(90, 143, 79, 255), width=2)
    d.ellipse([stem_x - 40, stem_bottom - 6, stem_x + 40, stem_bottom + 10],
              fill=(74, 55, 40, 255))
    # foot = "render remains  ->  spread mulch  ->  grow dinner"
    # fw = d.textlength(foot, font=small_font)
    # d.text(((W - fw) / 2, 312), foot, font=small_font, fill=(143, 127, 102, 255))
    img.convert("RGB").save(f"{MOD}/About/Preview.png")
    print("preview written")


if __name__ == "__main__":
    os.makedirs(f"{MOD}/Textures/Things/Item", exist_ok=True)
    os.makedirs(f"{MOD}/Textures/Things/Building", exist_ok=True)
    gen_item()
    gen_mulch()
    gen_preview()
