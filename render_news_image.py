#!/usr/bin/env python3
"""Render the news-image-20261126 entry: one 1024x1024 front page summing
up the world news of Thursday 26 November 2026.

Every story below was first reported on 26 November 2026 in at least one
time zone, or dominated that morning's news cycle worldwide (Reuters, AP,
BBC, USTR, China Manned Space Agency, Colombian presidency). Figures are
as reported: tariff rates are the USTR proposal, Brent is the Wednesday
settle, casualty counts are the tolls officials gave. Claims that were
not confirmed are labelled as claims. The image is drawn with Pillow
only; output is deterministic (no timestamps, no random numbers), so
re-running produces identical bytes.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 246, 236)
INK = (24, 24, 22)
NAVY = (16, 38, 74)
RED = (172, 30, 30)
DARKRED = (128, 20, 20)
BLUE = (28, 68, 128)
STEEL = (70, 110, 150)
GOLD = (176, 132, 24)
GREY = (102, 100, 92)
LIGHT = (236, 231, 217)
PANEL = (255, 252, 244)
BARS = (28, 68, 128)
BAR_HI = (172, 30, 30)

FD = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FD + "DejaVuSerif-Bold.ttf"
SERIF = FD + "DejaVuSerif.ttf"
SANS_B = FD + "DejaVuSans-Bold.ttf"
SANS = FD + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, max_w, text, fnt, fill=INK, leading=None):
    lines = wrap(draw, text, fnt, max_w)
    step = leading or int(fnt.size * 1.28)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def headline(draw, x, y, max_w, text, fnt, fill=INK, leading=None):
    return para(draw, x, y, max_w, text, fnt, fill=fill, leading=leading)


def kicker(draw, x, y, text, color=RED):
    fnt = font(SANS_B, 17)
    draw.text((x, y), text.upper(), font=fnt, fill=color)
    return y + 24


def rule(draw, x, y, w, color=INK, width=2):
    draw.line([(x, y), (x + w, y)], fill=color, width=width)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # page margin

    # ---- Masthead -----------------------------------------------------
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((mx, 14), "THE WORLD IN ONE PAGE", font=font(SERIF_B, 52),
           fill=(250, 246, 236))
    d.text((mx, 82), "THURSDAY  26  NOVEMBER  2026",
           font=font(SANS_B, 21), fill=(232, 196, 90))
    d.text((W - mx - 238, 84), "ONE DAY  •  ONE IMAGE",
           font=font(SANS_B, 17), fill=(200, 208, 224))
    rule(d, 0, 118, W, color=GOLD, width=4)

    # ---- Lead story: tariffs ------------------------------------------
    y = 140
    y = kicker(d, mx, y, "Trade  •  Washington proposes, the world reacts")
    y = headline(d, mx, y, 952,
                 "TRUMP PROPOSES SWEEPING NEW TARIFFS ON 14 NATIONS",
                 font(SERIF_B, 44), leading=50)
    y = para(d, mx, y + 4, 952,
             "China faces 20% — 40% if the trade truce fails — while the EU, "
             "Japan, South Korea, Taiwan and Switzerland face 15%, Vietnam up "
             "to 35% and India up to 25%. Hearings begin in January; nothing "
             "takes effect before then.",
             font(SANS, 19), leading=25)
    y += 12
    # Tariff bar chart: proposed capped rates (USTR, 25 Nov 2026)
    bars = [("China", 20, BAR_HI, "20%  (40% if truce fails)"),
            ("Vietnam", 35, BARS, "35%  (20% with a deal)"),
            ("India", 25, BARS, "25%  (17% with a deal)"),
            ("EU · Japan · Korea · Taiwan · Swiss", 15, BARS, "15%"),
            ("Singapore", 20, BARS, "20%  (10% with a deal)")]
    chart_x = mx
    chart_w = 952
    max_rate = 40.0
    for label, rate, color, note in bars:
        d.text((chart_x, y), label, font=font(SANS_B, 17), fill=INK)
        bar_x = chart_x + 330
        bar_w = int((chart_w - 330 - 190) * rate / max_rate)
        d.rectangle([bar_x, y + 2, bar_x + bar_w, y + 18], fill=color)
        d.text((bar_x + bar_w + 10, y), note, font=font(SANS, 16),
               fill=GREY)
        y += 26
    rule(d, mx, y + 4, 952, color=GREY, width=1)
    y += 16

    # ---- Middle row: oil + Egypt --------------------------------------
    col_w = 466
    left_x, right_x = mx, mx + 486
    top_y = y
    # Oil
    y1 = kicker(d, left_x, top_y, "Energy  •  Middle East")
    y1 = headline(d, left_x, y1, col_w,
                  "Houthis claim strike on Saudi Arabia's biggest refinery",
                  font(SERIF_B, 25), leading=29)
    y1 = para(d, left_x, y1 + 4, col_w,
              "Brent crude settles at $94.61, up 3.5%, after the Houthis say "
              "they hit the Ras Tanura refinery and Riyadh's financial "
              "district. Saudi Arabia says it shot down four drones; the "
              "claim is unconfirmed.",
              font(SANS, 17), leading=22)
    # Egypt
    y2 = kicker(d, right_x, top_y, "Disaster  •  Egypt")
    y2 = headline(d, right_x, y2, col_w,
                  "Tanker fire on Cairo ring road kills at least 31",
                  font(SERIF_B, 25), leading=29)
    y2 = para(d, right_x, y2 + 4, col_w,
              "A fuel tanker overturns and explodes on the Greater Cairo "
              "Ring Road, setting fire to more than two dozen cars. At "
              "least 21 people are injured; the toll is expected to rise.",
              font(SANS, 17), leading=22)
    y = max(y1, y2) + 10
    rule(d, mx, y, 952, color=GREY, width=1)
    d.line([(mx + 476, top_y), (mx + 476, y - 6)], fill=GREY, width=1)
    y += 14

    # ---- Bottom row: three stories ------------------------------------
    col3 = 304
    xs = [mx, mx + 324, mx + 648]
    top_y = y
    # Russia
    y1 = kicker(d, xs[0], top_y, "War  •  Ukraine")
    y1 = headline(d, xs[0], y1, col3,
                  "Leaked figures: nearly 500,000 Russian soldiers dead",
                  font(SERIF_B, 22), leading=26)
    y1 = para(d, xs[0], y1 + 4, col3,
              "BBC analysis of leaked Rosstat death records puts the toll "
              "at 490,334 since February 2022. War is now the leading cause "
              "of death for Russians aged 18 to 24.",
              font(SANS, 16), leading=21)
    # Space
    y2 = kicker(d, xs[1], top_y, "Space  •  China–Pakistan")
    y2 = headline(d, xs[1], y2, col3,
                  "Pakistan's first astronaut reaches Tiangong station",
                  font(SERIF_B, 22), leading=26)
    y2 = para(d, xs[1], y2 + 4, col3,
              "Shenzhou-24 docks with China's space station. Muhammad "
              "Zeeshan Ali is the first Pakistani in orbit and the first "
              "foreign visitor to Tiangong.",
              font(SANS, 16), leading=21)
    # Colombia
    y3 = kicker(d, xs[2], top_y, "Americas  •  Colombia")
    y3 = headline(d, xs[2], y3, col3,
                  "20 hostages freed in Cartagena supermarket siege",
                  font(SERIF_B, 22), leading=26)
    y3 = para(d, xs[2], y3 + 4, col3,
              "Security forces storm an Exito store in Cartagena after a "
              "15-hour stand-off, freeing the last hostages. One gunman is "
              "killed; four are detained.",
              font(SANS, 16), leading=21)
    y = max(y1, y2, y3) + 12
    for gx in (mx + 314, mx + 638):
        d.line([(gx, top_y), (gx, y - 8)], fill=GREY, width=1)
    rule(d, mx, y, 952, color=INK, width=2)
    y += 10

    # ---- Footer ticker --------------------------------------------------
    y = para(d, mx, y, 952,
             "ALSO TODAY:  Fed Beige Book sees modest growth and stubborn "
             "price pressure  •  Taiwan to answer the US tariff plan at "
             "08:30  •  Stocks fall as tariff fears spread  •  OPEC+ meets "
             "Sunday on 2027 output  •  Sources: Reuters, AP, BBC, USTR, "
             "CMSA.",
             font(SANS_B, 15), fill=GREY, leading=20)

    img.save("entry.png", format="PNG")


if __name__ == "__main__":
    main()
