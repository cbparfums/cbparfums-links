from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter

OUT = "."
ATT = "/mnt/user-data/attachments/c2c1ca9e-24c4-5ac6-8bcf-56fe101703b1"
BG = (52, 30, 21)
CARD = (243, 236, 226)
SHADE = (210, 196, 178)
INK = (52, 30, 21)
LIGHT = (244, 237, 227)
MUTED = (196, 168, 146)
GOLD = (214, 176, 112)
HOT = (240, 192, 78)

FD = "/usr/share/fonts"
LORA = f"{FD}/truetype/google-fonts/Lora-Variable.ttf"
LORA_I = f"{FD}/truetype/google-fonts/Lora-Italic-Variable.ttf"
I_R = f"{FD}/opentype/inter/Inter-Regular.otf"
I_M = f"{FD}/opentype/inter/Inter-Medium.otf"
I_SB = f"{FD}/opentype/inter/Inter-SemiBold.otf"
I_B = f"{FD}/opentype/inter/Inter-Bold.otf"


def F(p, s):
    return ImageFont.truetype(p, s)


def tw(d, t, f, tr=0):
    return sum(d.textlength(c, font=f) + tr for c in t) - tr if tr else d.textlength(t, font=f)


def ct(d, cx, y, t, f, fill, tr=0):
    x = cx - tw(d, t, f, tr) / 2
    for c in (t if tr else [t]):
        d.text((x, y), c, font=f, fill=fill)
        if tr:
            x += d.textlength(c, font=f) + tr


def badge(img, cx, cy, r, pct):
    S = r * 2 + 20
    lay = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse((10, 10, S - 10, S - 10), fill=HOT)
    d.ellipse((22, 22, S - 22, S - 22), outline=INK, width=3)
    f1 = F(I_B, int(r * 0.6))
    t = f"-{pct}%"
    d.text((S / 2 - d.textlength(t, font=f1) / 2, S / 2 - r * 0.5), t, font=f1, fill=INK)
    ct(d, S / 2, S / 2 + r * 0.2, "OFF", F(I_B, int(r * 0.26)), INK, 6)
    lay = lay.rotate(12, resample=Image.BICUBIC)
    img.paste(lay, (int(cx - S / 2), int(cy - S / 2)), lay)


def make(name, src, crop, marca, nome, extra, de, por, quando, pct):
    W, H = 1080, 1080
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    cx = W / 2
    d.rectangle((32, 32, W - 32, H - 32), outline=GOLD, width=2)
    ct(d, cx, 74, "OFERTA DO DIA  ·  C&B PARFUMS", F(I_SB, 22), GOLD, 5)

    box = (300, 130, 780, 600)
    d.rounded_rectangle(box, radius=40, fill=CARD)
    b = Image.open(src if src.startswith("/") else f"{ATT}/{src}").convert("RGB").crop(crop)
    if b.height > 2000:
        b = b.resize((round(b.width * 1000 / b.height), 1000), Image.LANCZOS)
    b = b.point(lambda v: 255 if v > 246 else v)
    h = 400
    w = round(h * b.width / b.height)
    b = b.resize((w, h), Image.LANCZOS)
    x = int((box[0] + box[2]) / 2 - w / 2)
    y = box[3] - 30 - h
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse((x + w * 0.1, box[3] - 44, x + w * 0.9, box[3] - 18), fill=150)
    img.paste(Image.new("RGB", (W, H), SHADE), (0, 0), m.filter(ImageFilter.GaussianBlur(10)))
    img.paste(ImageChops.multiply(b, img.crop((x, y, x + w, y + h))), (x, y))
    badge(img, 790, 215, 88, pct)
    d = ImageDraw.Draw(img)

    ct(d, cx, 630, marca.upper(), F(I_SB, 22), GOLD, 6)
    ct(d, cx, 664, nome, F(LORA, 62), LIGHT)
    ct(d, cx, 752, extra, F(LORA_I, 34), MUTED)

    fde = F(I_R, 34)
    t = "de " + de
    x0 = cx - d.textlength(t, font=fde) / 2
    d.text((x0, 818), t, font=fde, fill=MUTED)
    d.line((x0 + d.textlength("de ", font=fde), 839, x0 + d.textlength(t, font=fde), 839), fill=MUTED, width=3)
    fp, fl = F(I_B, 96), F(LORA_I, 44)
    wl, wp = d.textlength("por ", font=fl), d.textlength(por, font=fp)
    x0 = cx - (wl + wp) / 2
    d.text((x0, 900), "por ", font=fl, fill=LIGHT)
    d.text((x0 + wl, 862), por, font=fp, fill=HOT)
    ct(d, cx, 980, quando, F(I_M, 26), MUTED)
    img.save(f"{OUT}/{name}.png")


