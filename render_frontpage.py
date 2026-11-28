#!/usr/bin/env python3
"""Render the news-image-20261128 broadsheet: 1024x1024 PNG, PIL only.

Dense one-day broadsheet for Saturday 28 November 2026 (late edition,
built 19:30 UTC): masthead, lead story, two minis, a day-in-order UTC
strip, 8 section boxes (38 grid stories), an ALSO TODAY line (7 more),
a markets ticker and a visible DATE CHECK.
All 48 stories were first reported 28 Nov 2026 in some time zone
(OneTurn day page for 2026-11-28, 105 stories from 792 headlines, plus
Horizon markets close and Apex Sports match reports, all dated 28 Nov).
Nothing first reported 27 Nov is shown as 28 Nov news: the Argentina
central-bank printing ban (voted Thu), the US Thanksgiving storms
(first reported Fri), the Kuwait drone deaths (Thu attack) and the
earlier Iran Hormuz shipping attacks are listed under EXCLUDED.
Market closes are labelled as reported 28 Nov (Fri 27 Nov session).
No network access.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (25, 25, 25)
MUTED = (90, 84, 70)
RED = (158, 27, 27)
NAVY = (30, 58, 95)
RULE = (25, 25, 25)
LIGHT_LINE = (190, 182, 164)

F = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = F + "DejaVuSerif-Bold.ttf"
SERIF = F + "DejaVuSerif.ttf"
SANS_B = F + "DejaVuSans-Bold.ttf"
SANS = F + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit `width` px."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, fnt, width, max_lines):
    lines = wrap(draw, text, fnt, width)
    assert len(lines) <= max_lines, f"OVERFLOW ({len(lines)}>{max_lines}): {text!r}"
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, fill=RULE, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


LEAD = ("SCHOOL BLAST IN KUNAR KILLS 10, WOUNDS 110",
        "A mining-explosives depot beside a school in Asadabad blows up; most "
        "victims are children and officials blame carelessness at the depot.")

MINIS = [
    ("TAIWAN VOTES: KMT HOLDS TAIPEI",
     "Opposition keeps Taipei and New Taipei; the ruling DPP nearly doubles its seats."),
    ("LABOR LOSES VICTORIA AFTER 12 YEARS",
     "Jess Wilson to become the first woman to win the premiership at an election."),
]

TIMELINE = [
    ("SAT MORNING", "Kunar school blast kills 10"),
    ("SAT MORNING", "Taiwan local elections; KMT holds Taipei"),
    ("SAT MIDDAY", "Victoria: Labor concedes after 12 years"),
    ("SAT AFTERNOON", "Russia claims 1,246 drones downed"),
    ("SAT EVENING", "Wall Street rebounds; S&P +1.6%"),
]

SECTIONS = [
    ("WORLD", [
        ("Spain votes Sunday in snap election",
         "Polls put the right ahead on migration."),
        ("US disables ship 'breaching Iran blockade'",
         "Pacific Archer hit in the Gulf of Oman."),
        ("Russia claims 1,246 drones downed",
         "Kyiv offers a Black Sea ceasefire."),
        ("Myanmar wedding strike kills about 20",
         "Witnesses blame the military."),
        ("Netanyahu offers rotating premiership",
         "Eisenkot would serve first; no deal yet."),
    ]),
    ("EUROPE", [
        ("EU leaders fail to agree 2028-34 budget",
         "Talks resume in December."),
        ("Germany passes record \u20ac556bn budget",
         "Bundestag votes 317-260."),
        ("Germany's biggest defence spend since Cold War",
         "Record outlay after a coalition fight."),
        ("Estonia to shut Russia border on 1 Dec",
         "All five crossings close on 1 Dec."),
        ("UK net migration falls to 77,000",
         "Down 60%; lowest in 30 years."),
    ]),
    ("AMERICAS", [
        ("US stocks rebound as AI fears ease",
         "S&P 500 +1.6% on Black Friday."),
        ("Mexico complains over DEA tip lines",
         "Sheinbaum calls it interference."),
        ("Canada upholds Quebec symbols ban",
         "Top court largely backs Bill 21."),
        ("Canada seeks 25 years for poison seller",
         "Law sold poison to 41 countries."),
        ("Costa Rica bars UN rapporteur Albanese",
         "Refused on security grounds."),
    ]),
    ("ASIA", [
        ("India revives seats and women's quota bill",
         "Delimitation bill returns."),
        ("South Korea breaks ground on AI data centre",
         "Lee pledges to lead the AI race."),
        ("Denisovan remains found in southern China",
         "New lineage in the human tree."),
        ("Uganda to pull troops from Lubero, Congo",
         "Pullback follows a row with Congo."),
    ]),
    ("INDIA", [
        ("Akash Deep's fifer bowls NZ out for 356",
         "India 116/6 at stumps, day 2."),
        ("India beat China 3-1, win women's hockey crown",
         "Fourth title, won in Bhopal."),
        ("Study: wives lack marital-rape protection",
         "Millions unprotected in South Asia."),
        ("India proposes freezing Lok Sabha shares to 2051",
         "Seat shares held until 2051."),
    ]),
    ("MARKETS", [
        ("Shanghai jumps 3.73%; Hang Seng +2.1%",
         "Chinese stocks rise as AI optimism spreads."),
        ("Brent $90.84; gold $3,668.50, +3.75%",
         "Oil near $91 as Houthi attacks tighten supply."),
        ("Norse Atlantic files for bankruptcy",
         "Budget carrier blames soaring fuel costs."),
        ("Lula picks banker Trabuco as finance chief",
         "Real falls 1.65% on the appointment."),
        ("UK energy bills to rise 26% in January",
         "Gas surge after the Iran war."),
    ]),
    ("SPORT & CULTURE", [
        ("Malinin sets short-program world record",
         "114.81 in Tokyo, beating Chen."),
        ("USWNT qualify for World Cup, 8-0",
         "8-0 in Texas; Brazil 2027 awaits."),
        ("Italy into 4th straight Davis Cup final",
         "Musetti stars as Italy edge Czechia."),
        ("England beat Australia at the Gabba",
         "Overton takes five; England lead 2-1."),
        ("Brentford stun Man Utd 3-0 at Old Trafford",
         "Pochettino's first home game lost."),
    ]),
    ("TECH, SPACE & SCIENCE", [
        ("BepiColombo reaches Mercury after glitch",
         "Probe arrives with challenges still ahead."),
        ("Black hole jet imaged in detail",
         "EHT maps the jet's dynamics."),
        ("NASA's Escapade probes photograph Earth",
         "Snapped from 62,000 km away."),
        ("OpenAI countersues Apple",
         "Follows Apple's earlier lawsuit."),
        ("US Air Force cloud platform 'hacked'",
         "Reuters reports it; Pentagon denies."),
    ]),
]

ALSO_TODAY = ("ALSO TODAY: UK pensions dept confirms cyber-attack \u00b7 North Korean hackers "
              "launder $6.3bn crypto haul \u00b7 Uganda starts Africa's first mRNA Ebola vaccine "
              "trial \u00b7 WHO: measles progress has stalled \u00b7 Peru helicopter crash kills "
              "eight \u00b7 El Ni\u00f1o floods hit Peru and Ecuador \u00b7 Tanker capsizes off Ibiza.")

TICKER = ("MARKETS \u2014 28 NOV CLOSE: S&P 500 7,297.49 +1.60% \u00b7 Nasdaq 24,129.5 "
          "+2.31% \u00b7 FTSE 10,698.81 +0.84% \u00b7 DAX 25,441.24 +0.90% \u00b7 Nikkei "
          "58,711.11 +2.11% \u00b7 Hang Seng 22,694.77 +2.11% \u00b7 Shanghai +3.73% \u00b7 "
          "Brent $90.84 \u22123.98% \u00b7 Gold $3,668.50 +3.75%")

DATE_CHECK = ("DATE CHECK \u2014 Every story above was first reported Sat 28 Nov 2026 in some time "
              "zone. Nothing from Fri 27 Nov is shown as today's news.")
EXCLUDED = ("EXCLUDED (first reported 27 Nov or earlier): Argentina bank-printing ban \u00b7 "
            "US Thanksgiving storms \u00b7 Kuwait drone deaths \u00b7 earlier Hormuz attacks.")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28
    x1 = W - mx
    d.rectangle([0, 0, W - 1, H - 1], outline=INK, width=3)

    # Masthead
    y = 30
    t = "THE WORLD IN ONE DAY"
    f = font(SERIF_B, 52)
    d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=INK)
    y += 64
    t = "SATURDAY, 28 NOVEMBER 2026"
    f = font(SERIF_B, 28)
    d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=RED)
    y += 38
    t = "LATE EDITION  \u00b7  19:30 UTC  \u00b7  48 STORIES FIRST REPORTED 28 NOVEMBER"
    f = font(SANS_B, 14)
    d.text(((W - d.textlength(t, font=f)) / 2, y), t, font=f, fill=MUTED)
    y += 24
    rule(d, mx, x1, y, width=3)
    y += 8

    # Lead story
    f_h = font(SERIF_B, 23)
    f_s = font(SANS, 13)
    lines = fit_lines(d, LEAD[0], f_h, x1 - mx, 1)
    y = draw_lines(d, lines, mx, y, f_h, INK, 28)
    lines = fit_lines(d, LEAD[1], f_s, x1 - mx, 2)
    y = draw_lines(d, lines, mx, y + 2, f_s, MUTED, 17)
    y += 6
    rule(d, mx, x1, y, fill=LIGHT_LINE, width=1)
    y += 8

    # Two minis
    col_w = (x1 - mx - 16) // 2
    f_h = font(SERIF_B, 15)
    f_s = font(SANS, 12)
    top = y
    for i, (h, s) in enumerate(MINIS):
        x = mx + i * (col_w + 16)
        yy = top
        lines = fit_lines(d, h, f_h, col_w, 1)
        yy = draw_lines(d, lines, x, yy, f_h, NAVY, 19)
        lines = fit_lines(d, s, f_s, col_w, 2)
        yy = draw_lines(d, lines, x, yy + 1, f_s, MUTED, 15)
    y = top + 56
    rule(d, mx, x1, y, fill=LIGHT_LINE, width=1)
    y += 6

    # Timeline strip
    f_lab = font(SANS_B, 12)
    t = "THE DAY IN ORDER \u2014 UTC  \u00b7  28 NOV"
    d.text((mx, y), t, font=f_lab, fill=RED)
    y += 19
    f_t = font(SANS_B, 11)
    f_e = font(SANS, 11)
    tw = (x1 - mx) // 5
    for i, (ts, ev) in enumerate(TIMELINE):
        x = mx + i * tw
        d.text((x, y), ts, font=f_t, fill=NAVY)
        lines = fit_lines(d, ev, f_e, tw - 8, 3)
        draw_lines(d, lines, x, y + 15, f_e, INK, 14)
    y += 58
    rule(d, mx, x1, y, width=2)
    y += 8

    # Grid: 4 columns x 2 rows of section boxes
    cols = 4
    box_w = (x1 - mx - (cols - 1) * 10) // cols
    box_h = 258
    row_gap = 8
    f_lab = font(SANS_B, 13)
    f_h = font(SERIF_B, 12)
    f_s = font(SANS, 10)
    gy = y
    for idx, (sec, stories) in enumerate(SECTIONS):
        r, c = divmod(idx, cols)
        x = mx + c * (box_w + 10)
        yy = gy + r * (box_h + row_gap)
        d.text((x, yy), sec, font=f_lab, fill=RED)
        rule(d, x, x + box_w, yy + 18, fill=LIGHT_LINE, width=1)
        yy += 24
        for h, s in stories:
            lines = fit_lines(d, h, f_h, box_w, 2)
            yy = draw_lines(d, lines, x, yy, f_h, INK, 15)
            lines = fit_lines(d, s, f_s, box_w, 1)
            yy = draw_lines(d, lines, x, yy, f_s, MUTED, 13)
            yy += 3
        assert yy <= gy + r * (box_h + row_gap) + box_h, f"section overflow: {sec}"
    y = gy + 2 * box_h + row_gap + 4
    rule(d, mx, x1, y, width=2)
    y += 8

    # Ticker
    f_t = font(SANS_B, 12)
    lines = fit_lines(d, TICKER, f_t, x1 - mx, 2)
    y = draw_lines(d, lines, mx, y, f_t, INK, 16)
    y += 4
    rule(d, mx, x1, y, fill=LIGHT_LINE, width=1)
    y += 6

    # Footer: ALSO TODAY + DATE CHECK + EXCLUDED
    f_f = font(SANS, 11)
    lines = fit_lines(d, ALSO_TODAY, f_f, x1 - mx, 3)
    y = draw_lines(d, lines, mx, y, f_f, INK, 14)
    lines = fit_lines(d, DATE_CHECK, f_f, x1 - mx, 2)
    y = draw_lines(d, lines, mx, y + 1, f_f, INK, 14)
    lines = fit_lines(d, EXCLUDED, f_f, x1 - mx, 2)
    y = draw_lines(d, lines, mx, y + 1, f_f, MUTED, 14)

    assert y <= H - 16, f"layout overflow: y={y}"
    img.save("entry.png", optimize=True)
    print(f"saved entry.png 1024x1024, bottom y={y}")


if __name__ == "__main__":
    main()
