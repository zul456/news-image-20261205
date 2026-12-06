#!/usr/bin/env python3
"""Draw the 5 December 2026 news-image entry: a newspaper front page.

Six verified stories (Reuters, AP, CNN, Xinhua/SpaceNews):
1. United States: Nidal Hasan, convicted of the 2009 Fort Hood shooting
   that killed 13 and wounded 32, is executed by firing squad at Fort
   Hood, Texas -- the US military's first such execution since the
   Second World War. Pronounced dead at 1:17 p.m.
2. Middle East: Iran's military says on Saturday that the US F-16 lost
   near the Strait of Hormuz was shot down by another American jet;
   its Mehr agency withdraws an earlier claim of an Iranian shootdown.
   The pilot was rescued and is in good condition.
3. Ukraine: Russian attacks kill at least 12 people across Ukraine
   overnight and on Saturday, officials say, after missiles target
   Kyiv and the Kaniv hydroelectric dam on the Dnipro river.
4. Pakistan: separatist gunmen storm Barrick's Reko Diq copper-gold
   mine in Balochistan, killing at least five and taking about 30
   hostages, including two Australians. Troops rescue over 950 workers.
5. China: the Tianwen-2 probe collects its first samples from
   near-Earth asteroid 2016 HO3 (Kamo'oalewa) at 11:59 a.m. Beijing
   time. China is the third country to sample an asteroid; the samples
   return to Earth in late 2027.
6. Britain: MI6 chief Blaise Metreweli warns at the Doha Forum of
   "potentially catastrophic risks" from AI and urges crisis hotlines
   between the West and China. She also says Russia has suffered 1.6
   million casualties in Ukraine.
"""
from PIL import Image, ImageDraw, ImageFont

PAGE = 1024
CREAM = (247, 243, 232)
BLACK = (18, 18, 18)
CRIMSON = (158, 27, 27)
NAVY = (28, 64, 110)
MUTE = (90, 86, 76)
GOLD = (255, 214, 90)
SKY = (120, 160, 200)
DARK = (30, 32, 38)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def typeface(path, size):
    return ImageFont.truetype(path, size)


def split_lines(draw, text, font, max_width):
    """Greedy word wrap; returns the list of lines that fit max_width."""
    lines, current = [], ""
    for word in text.split():
        candidate = (current + " " + word).strip()
        if draw.textlength(candidate, font=font) <= max_width:
            current = candidate
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def paragraph(draw, x, y, text, font, max_width, leading=1.28):
    step = int(font.size * leading)
    for line in split_lines(draw, text, font, max_width):
        draw.text((x, y), line, font=font, fill=BLACK)
        y += step
    return y


def headline(draw, x, y, text, font, max_width):
    step = int(font.size * 1.12)
    for line in split_lines(draw, text, font, max_width):
        draw.text((x, y), line, font=font, fill=BLACK)
        y += step
    return y


def tagline(draw, x, y, text):
    draw.text((x, y), text.upper(), font=typeface(SANS_BOLD, 15), fill=CRIMSON)
    return y + 22


canvas = Image.new("RGB", (PAGE, PAGE), CREAM)
pen = ImageDraw.Draw(canvas)

# double frame
pen.rectangle([10, 10, PAGE - 11, PAGE - 11], outline=BLACK, width=3)
pen.rectangle([18, 18, PAGE - 19, PAGE - 19], outline=BLACK, width=1)

# ---- masthead ----
pen.text((PAGE // 2, 34), "THE WORLD", font=typeface(SERIF_BOLD, 92),
         fill=BLACK, anchor="mt")
pen.line([60, 140, PAGE - 60, 140], fill=BLACK, width=3)
pen.text((PAGE // 2, 150), "SATURDAY, 5 DECEMBER 2026",
         font=typeface(SANS_BOLD, 22), fill=BLACK, anchor="mt")
pen.text((PAGE // 2, 178), "Six stories from around the globe",
         font=typeface(SERIF, 19), fill=MUTE, anchor="mt")
pen.line([60, 208, PAGE - 60, 208], fill=BLACK, width=2)

# ---- lead story: Fort Hood execution ----
y = tagline(pen, 60, 226, "United States  ·  Justice")
y = headline(pen, 60, y, "Fort Hood shooter executed by firing squad",
             typeface(SERIF_BOLD, 44), 904)
y = paragraph(pen, 60, y + 6,
              "Nidal Hasan, convicted of killing 13 people and wounding 32 "
              "in the 2009 Fort Hood shooting, was executed by firing squad "
              "at Fort Hood, Texas, on Saturday — the US military's first "
              "such execution since the Second World War. He was pronounced "
              "dead at 1:17 p.m.",
              typeface(SERIF, 21), 904)
# illustration: flag at half-mast against a grey sky
ax, ay, aw, ah = 60, 470, 904, 62
pen.rectangle([ax, ay, ax + aw, ay + ah], fill=(52, 58, 68))
# pale sun
pen.ellipse([ax + aw - 76, ay + 8, ax + aw - 36, ay + 48], fill=(210, 208, 196))
# flag pole
pen.line([ax + 120, ay + 4, ax + 120, ay + ah], fill=CREAM, width=3)
pen.ellipse([ax + 116, ay + 2, ax + 124, ay + 10], fill=GOLD)
# flag at half-mast: stripes + canton
fx, fy, fw, fh = ax + 122, ay + 18, 150, 30
for i in range(7):
    col = CRIMSON if i % 2 == 0 else CREAM
    pen.rectangle([fx, fy + i * (fh // 7), fx + fw, fy + (i + 1) * (fh // 7)],
                  fill=col)
pen.rectangle([fx, fy, fx + 60, fy + 17], fill=NAVY)
for sx in range(fx + 8, fx + 56, 12):
    for sy in range(fy + 4, fy + 15, 6):
        pen.ellipse([sx, sy, sx + 3, sy + 3], fill=CREAM)
# ground line
pen.line([ax, ay + ah - 6, ax + aw, ay + ah - 6], fill=CREAM, width=2)
pen.line([60, 544, PAGE - 60, 544], fill=BLACK, width=2)

# ---- row 1: three stories, art on top, text below ----
COL, GAP = 288, 20
C1 = 60
C2 = C1 + COL + GAP
C3 = C2 + COL + GAP
ART_TOP, ART_H = 552, 60
TEXT_TOP = 622


def art_jet(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(96, 130, 168))
    # sun
    pen.ellipse([x + w - 52, y + 6, x + w - 22, y + 36], fill=GOLD)
    # clouds
    for cx, cy in [(x + 16, y + 14), (x + 60, y + 30), (x + 210, y + 10)]:
        pen.ellipse([cx, cy, cx + 44, cy + 12], fill=(235, 238, 242))
    # jet: fuselage, nose, tail, wing
    jx, jy = x + 90, y + 34
    pen.polygon([(jx, jy), (jx + 130, jy - 6), (jx + 150, jy),
                 (jx + 130, jy + 6)], fill=DARK)
    pen.polygon([(jx + 20, jy - 14), (jx + 34, jy - 14), (jx + 28, jy)],
                fill=DARK)
    pen.polygon([(jx + 60, jy), (jx + 96, jy + 16), (jx + 108, jy + 16),
                 (jx + 76, jy)], fill=DARK)
    # contrail
    pen.line([x + 8, jy + 2, jx - 6, jy + 2], fill=CREAM, width=3)


def art_dam(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(28, 64, 110))
    # sky glow / explosion flash
    pen.ellipse([x + w - 70, y + 4, x + w - 30, y + 34], fill=GOLD)
    pen.polygon([(x + w - 50, y + 34), (x + w - 44, y + 52),
                 (x + w - 56, y + 52)], fill=GOLD)
    # dam wall
    pen.rectangle([x + 20, y + 28, x + w - 20, y + h - 12], fill=(120, 124, 130))
    pen.line([x + 20, y + 28, x + w - 20, y + 28], fill=CREAM, width=3)
    # spillway water
    for wx in range(x + 40, x + w - 40, 36):
        pen.line([wx, y + 34, wx, y + h - 12], fill=SKY, width=5)
    # river below
    pen.rectangle([x, y + h - 12, x + w, y + h], fill=(60, 110, 150))


def art_mine(x, y, w, h):
    pen.rectangle([x, y, x + w, y + h], fill=(196, 164, 120))
    # mountains
    pen.polygon([(x, y + h), (x + 70, y + 12), (x + 140, y + h)],
                fill=(120, 96, 70))
    pen.polygon([(x + 110, y + h), (x + 200, y + 6), (x + w, y + h)],
                fill=(96, 76, 54))
    # mine headframe
    hx = x + w - 90
    pen.line([hx, y + h, hx + 18, y + 14], fill=DARK, width=4)
    pen.line([hx + 44, y + h, hx + 26, y + 14], fill=DARK, width=4)
    pen.line([hx, y + 40, hx + 44, y + 40], fill=DARK, width=3)
    pen.line([hx + 18, y + 14, hx + 26, y + 14], fill=DARK, width=3)
    # ground
    pen.rectangle([x, y + h - 10, x + w, y + h], fill=(80, 62, 44))


def column(x, kick_text, headline_text, body, art):
    pen.rectangle([x, ART_TOP, x + COL, ART_TOP + ART_H], outline=BLACK,
                  width=1)
    art(x + 1, ART_TOP + 1, COL - 2, ART_H - 2)
    yy = tagline(pen, x, TEXT_TOP, kick_text)
    yy = headline(pen, x, yy, headline_text, typeface(SERIF_BOLD, 22), COL)
    end = paragraph(pen, x, yy + 4, body, typeface(SERIF, 14), COL)
    assert end <= 820, f"column overflow: {kick_text} ends at {end}"
    return end


column(C1, "Middle East  ·  Hormuz",
       "Iran blames US jet for F-16 loss",
       "Iran's military said on Saturday the US F-16 lost near the "
       "Strait of Hormuz was shot down by another American jet. Mehr "
       "withdrew its claim of an Iranian shootdown.",
       art_jet)
column(C2, "Ukraine  ·  War",
       "Twelve killed as Russia hits Kyiv and dam",
       "Russian attacks killed at least 12 people across Ukraine "
       "overnight and on Saturday, officials said, after missiles "
       "targeted Kyiv and the Kaniv dam on the Dnipro.",
       art_dam)
column(C3, "Pakistan  ·  Security",
       "Gunmen seize hostages at Pakistan mine",
       "Separatist gunmen stormed Barrick's Reko Diq copper-gold mine "
       "in Balochistan, killing at least five and taking about 30 "
       "hostages, including two Australians.",
       art_mine)

pen.line([60, 826, PAGE - 60, 826], fill=BLACK, width=1)

# ---- row 2: two wide stories, no art ----
WIDE = 442
Y2 = 838


def wide(x, kick_text, headline_text, body):
    yy = tagline(pen, x, Y2, kick_text)
    yy = headline(pen, x, yy, headline_text, typeface(SERIF_BOLD, 24), WIDE)
    end = paragraph(pen, x, yy + 4, body, typeface(SERIF, 15), WIDE)
    assert end <= 962, f"wide overflow: {kick_text} ends at {end}"
    return end


wide(60, "China  ·  Space",
     "China samples an asteroid",
     "China's Tianwen-2 probe collected its first samples from "
     "near-Earth asteroid 2016 HO3 on Saturday, touching down at "
     "11:59 a.m. Beijing time — a first for China.")
wide(60 + WIDE + 20, "Britain  ·  Intelligence",
     "MI6 chief warns of AI risks",
     "MI6 chief Blaise Metreweli warned at the Doha Forum of "
     "'potentially catastrophic risks' from AI and urged crisis "
     "hotlines between the West and China.")

# ---- footer ----
pen.line([60, 968, PAGE - 60, 968], fill=BLACK, width=2)
pen.text((PAGE // 2, 978), "Sources: Reuters · AP · CNN · Xinhua",
         font=typeface(SANS, 15), fill=MUTE, anchor="mt")

canvas.save("/home/hatch/workspace/makefun/news-image-20261205-work/repo/entry.png",
            optimize=True)
print("saved")
