#!/usr/bin/env python3
"""make.fun bounty: Sum up 27 November 2026 world news in one image.

Entry program. Runs offline, writes exactly one image to /output/entry.png
(or $OUTPUT_PATH, or $OUTPUT_DIR/entry.png, or ./output/entry.png when
/output is not available). Deterministic: same input -> byte-identical PNG
on every run. Pillow + bundled fonts only; no network, no external data.
Fonts are bundled in fonts/ next to this file (subset DejaVu, copied from
the validated 11/26 entry and re-checked for this entry's glyphs).

News: stories first reported on Friday 27 November 2026 (built at ~22:20
UTC on 27 Nov, when the UTC day was nearly over; the day's news as
reported so far). Sources: Reuters, AP, Financial Times, Xinhua.
Lead: Tanker explodes on a mine in the Strait of Hormuz.
"""
import os
import textwrap
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_OUT = "/output/entry.png"

W = H = 1024
BG = (250, 248, 244)
INK = (18, 24, 38)
NAVY = (13, 30, 58)
GOLD = (198, 148, 52)
MUTED = (92, 98, 112)
RULE = (210, 205, 196)
BODY = (52, 58, 72)

SERIF_B = os.path.join(HERE, "fonts", "DejaVuSerif-Bold.subset.ttf")
SANS_B = os.path.join(HERE, "fonts", "DejaVuSans-Bold.subset.ttf")
SANS = os.path.join(HERE, "fonts", "DejaVuSans.subset.ttf")


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(text, width):
    out = []
    for para in text.split("\n"):
        out.extend(textwrap.wrap(para, width=width) or [""])
    return out


def draw_wrapped(d, x, y, text, fnt, fill, width_chars, leading):
    for ln in wrap(text, width_chars):
        d.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def resolve_output_path():
    if os.environ.get("OUTPUT_PATH"):
        return os.environ["OUTPUT_PATH"]
    if os.environ.get("OUTPUT_DIR"):
        return os.path.join(os.environ["OUTPUT_DIR"], "entry.png")
    return DEFAULT_OUT


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---------- header ----------
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.text((48, 20), "T H E   W O R L D   I N   O N E   P A G E",
           font=font(SANS_B, 19), fill=GOLD)
    d.text((48, 46), "27 NOVEMBER 2026", font=font(SERIF_B, 56), fill=(255, 255, 255))
    d.text((48, 112), "The day's world news, at a glance  |  Friday",
           font=font(SANS, 18), fill=(180, 190, 205))
    d.rectangle([48, 140, W - 48, 142], fill=GOLD)

    # ---------- lead story ----------
    y = 164
    d.text((48, y), "LEAD STORY", font=font(SANS_B, 15), fill=(150, 30, 30))
    y += 26
    y = draw_wrapped(d, 48, y, "Tanker explodes on a mine in Hormuz as Gulf war widens",
                     font(SERIF_B, 36), INK, 42, 44)
    y += 6
    y = draw_wrapped(d, 48, y,
                     "Iran's Guards say a tanker exploded after hitting a mine "
                     "north of Ghavam Island in the Strait of Hormuz. Kuwait "
                     "summoned Iran's envoy over the drone attack that killed "
                     "two Italians, the US disabled a vessel in the Gulf of "
                     "Oman, and Trump said victory was 'at hand'.",
                     font(SANS, 18), BODY, 78, 25)
    y += 12
    d.line([48, y, W - 48, y], fill=RULE, width=1)
    y += 14

    # ---------- story grid: 2 cols x 3 rows ----------
    stories = [
        ("EUROPE", (150, 30, 30),
         "EU summit collapses with no budget deal",
         "Leaders ended 12 hours of talks with no deal on the 2028-34 "
         "budget or a 45-billion-euro loan for Ukraine. They will try "
         "again on Dec 17-18."),
        ("UKRAINE", (20, 80, 140),
         "Trump tells Putin to 'pull back' in Europe",
         "Trump said he asked Putin to pull back military aggression "
         "throughout Europe and seek a quick Ukraine deal. He said "
         "Putin could attend the Dec G20 in Florida."),
        ("NORTH KOREA", (20, 80, 140),
         "North Korea halts missile shipments to Russia",
         "Pyongyang briefly halted missile deliveries to Russia after "
         "a diplomatic row, Kyiv's military intelligence said. Moscow "
         "said trade with Pyongyang is up a third this year."),
        ("ECB", (140, 90, 10),
         "Spain's De Cos to lead the ECB",
         "Eurozone leaders chose Pablo Hernandez de Cos, the first "
         "Spaniard to head the European Central Bank. He succeeds "
         "Christine Lagarde in February."),
        ("GAZA", (90, 50, 130),
         "Nine killed in Gaza as strikes go on",
         "Israeli strikes killed nine Palestinians overnight, including "
         "Hamas-appointed deputy education minister Khaled Abu Nada, "
         "a third night of attacks despite the ceasefire."),
        ("TECH", (20, 110, 70),
         "Nvidia halts AI server shipments",
         "Nvidia told Dell and Supermicro to halt AI server shipments "
         "to Malaysia, Singapore, Thailand and Indonesia under tighter "
         "US export rules aimed at China."),
    ]
    col_y = [y, y]
    for i, (tag, color, head, body) in enumerate(stories):
        x = 48 if i % 2 == 0 else 528
        cy = col_y[i % 2]
        d.text((x, cy), tag, font=font(SANS_B, 14), fill=color)
        cy += 22
        cy = draw_wrapped(d, x, cy, head, font(SERIF_B, 21), INK, 30, 26)
        cy += 4
        cy = draw_wrapped(d, x, cy, body, font(SANS, 15), BODY, 48, 20)
        cy += 14
        col_y[i % 2] = cy

    y = max(col_y) + 2
    d.line([48, y, W - 48, y], fill=RULE, width=1)
    y += 12

    # ---------- also / footer ----------
    d.text((48, y), "ALSO ON 27 NOVEMBER", font=font(SANS_B, 14), fill=MUTED)
    y += 22
    y = draw_wrapped(d, 48, y,
                     "Bills edge Chiefs 13-10 on Thanksgiving  |  China stocks "
                     "post biggest daily rise in two years  |  Macy's parade "
                     "postponed for the first time",
                     font(SANS, 15), BODY, 78, 20)
    y += 10
    d.text((48, H - 26), "Sources: Reuters, AP, Financial Times, Xinhua  |  27 November 2026  |  One image, one day",
           font=font(SANS, 13), fill=MUTED)

    path = resolve_output_path()
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        img.save(path)
    except OSError:
        path = os.path.join(HERE, "output", "entry.png")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        img.save(path)
    print("wrote", path, img.size)


if __name__ == "__main__":
    main()
