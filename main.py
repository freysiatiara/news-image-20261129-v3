"""News Image 29 Nov 2026 v3 — one-day front page, drawn fresh in this session.

Entrypoint: python3.13 main.py (stdlib only). Writes entry.png to
$MAKEFUN_OUTPUT_DIR, else /output, else ./out. Deterministic: two runs
write identical bytes. All 46 stories were verified against live reporting
of Sunday 29 November 2026 (web research, 30 Nov 2026) and against the
live top-50 board; the gap attacked vs our v1 (31 stories, lead with no
result, no Zelensky / Shenzhou / Swiss / Crete / Sudan / miners stories):
breadth 31 -> 46, a lead that carries the Spain RESULT, and the missing
marquee stories of the day.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from draw import (Canvas, CREAM, INK, RED, NAVY, GREY, LIGHT, WHITE, GOLD,
                  GREEN, BLUE, SKY, SEA, LAND, ORANGE, SCENES, BADGE_COLORS,
                  draw_map)

W = 1024
H = 1024
M = 14  # outer margin

FEATURES = [
    dict(n=1, place='MADRID', region='Europe', field='Election',
         badge='CONFIRMED', scene='parliament',
         headline="Spain's right wins 186 of 350 seats",
         summary=("PP 132 + Vox 52 + UPN 2 pass 176; PSOE 116. Sánchez concedes. "
                  "Turnout 80%, a record."),
         source='Interior Ministry · Reuters'),
    dict(n=2, place='STRAIT OF HORMUZ', region='Middle East', field='Shipping',
         badge='CLAIM', scene='tanker',
         headline='Iran claims two tankers hit mines',
         summary=("IRGC: a supertanker with 2M barrels hit a mine near Khasab; a "
                  "second caught fire. CENTCOM sank a mine-laying drone."),
         source='Tasnim · CENTCOM'),
    dict(n=3, place='KYIV', region='Europe', field='War',
         badge='CONFIRMED', scene='dove',
         headline='Zelensky offers front-line ceasefire',
         summary=('"A very big compromise," he tells Al Jazeera: stop where armies '
                  'stand, then talk. Trump calls it progress; Moscow silent.'),
         source='Al Jazeera · Kyiv Post'),
    dict(n=4, place='INNER MONGOLIA', region='East Asia', field='Space',
         badge='OFFICIAL', scene='capsule',
         headline='Shenzhou-23 lands, Pakistani in space',
         summary=('21:21 UTC. Muhammad Zeeshan Ali, first foreigner on Tiangong, '
                  'home after 5 days with Zhang Zhiyuan and Lai Ka-ying.'),
         source='Xinhua · CMSA'),
    dict(n=5, place='BERN', region='Europe', field='Referendum',
         badge='OFFICIAL', scene='ballot',
         headline='Swiss voters ease arms export limits',
         summary=('54.3% yes; polls shut 11:00 GMT. Fireworks ban wins 59.8%; '
                  'VAT hike for pensions rejected by 55.2%.'),
         source='swissinfo · Reuters'),
    dict(n=6, place='KOHLU', region='South Asia', field='Attack',
         badge='REPORTED', scene='mine',
         headline='Gunmen kill 11 miners in Balochistan',
         summary=('Two trucks ambushed in Kohlu; Chamalang miners taken to the '
                  'hills and shot. Drivers freed; no group claims it.'),
         source='Reuters · Dawn'),
    dict(n=7, place='WEST KORDOFAN', region='Africa', field='War',
         badge='REPORTED', scene='drone',
         headline='Drones kill 14 civilians in Sudan',
         summary=('8 die in a vehicle bound for Ghubeish market; 6 in a '
                  'restaurant. Monitors blame army drones; the army denies it.'),
         source='AFP · Sudan Tribune'),
    dict(n=8, place='CRETE', region='Europe', field='Migration',
         badge='OFFICIAL', scene='boat',
         headline='Crete sees 1,700+ arrivals in 48 hours',
         summary=("245 rescued Sunday; about 2,500 now on the island, the year's "
                  "worst 48 hours. Two bodies found on Gavdos."),
         source='Reuters · Coast guard'),
    dict(n=9, place='BOLOGNA', region='Europe', field='Tennis',
         badge='CONFIRMED', scene='trophy',
         headline='Italy win 4th Davis Cup in a row',
         summary=('2–1. Musetti beats Jodar, then wins the doubles with Vavassori '
                  '6–2 7–5 over Alcaraz and Granollers. 17 ties in a row.'),
         source='Reuters · ITF'),
    dict(n=10, place='CAPE CANAVERAL', region='North America', field='Space',
         badge='CONFIRMED', scene='rocket',
         headline='SpaceX launches Cygnus XL to the ISS',
         summary=('15:47 UTC, about 11,000 lb of cargo aboard; CRS-25 docks 1 Dec. '
                  'The ship is named for Jim Lovell.'),
         source='NASA · SpaceX'),
    dict(n=11, place='QUITO', region='Latin America', field='Election',
         badge='CONFIRMED', scene='vote',
         headline='Ecuador votes; Quito mayor Muñoz leads',
         summary=('39.9% with 99% counted. Guayaquil too close to call: Viteri '
                  '36.3%, Icaza 36.0%; no winner declared.'),
         source='CNE · Primicias'),
    dict(n=12, place='TAIPEI', region='East Asia', field='Election',
         badge='CONFIRMED', scene='tower',
         headline='KMT keeps Taipei; DPP doubles its map',
         summary=('KMT 11 of 22, DPP 10; count finished overnight. Nuclear '
                  'referendum passes with 7,434,677 yes votes.'),
         source='CEC · Focus Taiwan'),
    dict(n=13, place='JERUSALEM', region='Middle East', field='Politics',
         badge='REPORTED', scene='knesset',
         headline='Netanyahu offers Eisenkot first turn',
         summary=('Unity deal would let the ex-general serve first; talks open '
                  'today. Eisenkot has not accepted.'),
         source='Reuters · BBC'),
    dict(n=14, place='TIRANA', region='Europe', field='Unrest',
         badge='REPORTED', scene='protest',
         headline='Tear gas at Tirana anti-Rama protest',
         summary=('Thousands outside government buildings; 30 hurt as police clear '
                  'the square. Second day of clashes.'),
         source='Reuters · AFP'),
]

# (text, region, field) — stories 15..46, each with its source named.
ALSO = [
    ('Kyiv: 101 of 140 Russian drones downed', 'Europe', 'War', 'Air Force'),
    ('Moscow: says it downed 1,017 drones', 'Europe', 'War', 'MoD'),
    ('Ukraine: Russian strikes kill at least 3', 'Europe', 'War', 'AP'),
    ('Russia: drones hit a rubber factory', 'Europe', 'War', 'Kyiv Independent'),
    ('Albania: second day of street clashes', 'Europe', 'Unrest', 'EuroNews'),
    ('Moldova: Gagauzia elects a governor', 'Europe', 'Election', 'Moldova 1'),
    ('Vatican: Pope Leo XIV opens Advent', 'Europe', 'Religion', 'Vatican News'),
    ('Football: Arsenal 2–2 Man City', 'Europe', 'Sport', 'Premier League'),
    ('Rugby: France beat South Africa 40–34', 'Europe', 'Sport', 'AP'),
    ('MotoGP: Fernandez wins in Valencia', 'Europe', 'Sport', 'MotoGP'),
    ('Chess: Sindarov leads Gukesh 3–2 in Geneva', 'Europe', 'Chess', 'FIDE'),
    ('Israel: cabinet backs Gaza force pilot', 'Middle East', 'Politics', 'France 24'),
    ('Riyadh: says it downed 3 missiles', 'Middle East', 'War', 'Coalition'),
    ('Pakistan: to send troops to Saudi Arabia', 'South Asia', 'Politics', 'AP'),
    ('Gulf: US says it hit Iran mine boat', 'Middle East', 'War', 'CENTCOM'),
    ('Iran: says US drone hit a fishing boat', 'Middle East', 'War', 'Xinhua'),
    ('Jordan: church attack toll rises to 10', 'Middle East', 'War', 'Petra'),
    ('OPEC+: puts off 2027 quotas until June', 'World', 'Economy', 'OPEC'),
    ('Formula 1: Antonelli wins Qatar Grand Prix', 'Middle East', 'Sport', 'F1'),
    ('Kazakhstan: council elections, 58.6% turnout', 'Central Asia', 'Election', 'CEC'),
    ('Libya: recalls its ambassador to Ukraine', 'Middle East', 'Diplomacy', 'AA'),
    ('Algeria: FLN leads local election results', 'Africa', 'Election', 'ANIE'),
    ('DR Congo: Ebola deaths pass 6,000', 'Africa', 'Health', 'AFP'),
    ('Karachi: building collapse toll rises to 16', 'South Asia', 'Disaster', 'Dawn'),
    ('India: highway crash kills 13 pilgrims', 'South Asia', 'Disaster', 'Police'),
    ('Seoul: Kim–Xi summit not confirmed', 'East Asia', 'Diplomacy', 'Korea Times'),
    ('China: rocket puts 4 satellites in orbit', 'East Asia', 'Space', 'Xinhua'),
    ('New Zealand: Luxon holds coalition talks', 'Oceania', 'Politics', 'Reuters'),
    ('Cricket: NZ lead India by 243 runs', 'South Asia', 'Sport', 'Cricinfo'),
    ('United States: storms delay over 5,000 flights', 'North America', 'Weather', 'AP'),
    ('Haiti: El Salvador ultimatum to gangs', 'Latin America', 'Politics', 'Europa Press'),
    ('Brazil: storm floods Juiz de Fora', 'Latin America', 'Disaster', 'Agência Brasil'),
]

MAP_PINS = [
    (0.48, 0.24, 1), (0.68, 0.42, 2), (0.58, 0.18, 3), (0.86, 0.20, 4),
    (0.50, 0.28, 5), (0.74, 0.38, 6), (0.56, 0.55, 7), (0.56, 0.37, 8),
    (0.53, 0.30, 9), (0.16, 0.38, 10), (0.20, 0.64, 11), (0.93, 0.40, 12),
    (0.64, 0.38, 13), (0.55, 0.33, 14),
]


def region_counts():
    out = {}
    for f in FEATURES:
        out[f['region']] = out.get(f['region'], 0) + 1
    for a in ALSO:
        out[a[1]] = out.get(a[1], 0) + 1
    return out


def field_count():
    s = set()
    for f in FEATURES:
        s.add(f['field'])
    for a in ALSO:
        s.add(a[2])
    return len(s)


# ------------------------------------------------------------------ layout

def badge_chip(cv, x, y, label):
    c = BADGE_COLORS[label]
    w = len(label) * 6 + 8
    cv.fill_rect(x, y, w, 11, c)
    cv.text(x + 4, y + 2, label, 1, WHITE)
    return w


def num_badge(cv, x, y, n):
    cv.circle(x + 8, y + 8, 8, RED)
    s = str(n)
    cv.text(x + 8 - (len(s) * 6) // 2 + 1, y + 5, s, 1, WHITE)


def draw_lead(cv, x, y, w, h, f):
    cv.fill_rect(x, y, w, h, WHITE)
    cv.rect(x, y, w, h, INK, 1)
    px, py = x + 8, y + 7
    num_badge(cv, px, py, f['n'])
    cv.text(px + 20, py + 4, f['place'] + ' · ' + f['region'].upper()
            + ' · ' + f['field'].upper(), 1, INK)
    badge_chip(cv, x + w - 66, py + 2, f['badge'])
    hy = py + 18
    for ln in cv.wrap(f['headline'], w - 16, 3):
        cv.text(px, hy, ln, 3, INK)
        hy += 22
    # scene left, seat chart right
    sy = hy + 4
    SCENES[f['scene']](cv, px, sy, 150, 60)
    bx = px + 160
    bw = w - 16 - 160
    segs = [('PP 132', 132, BLUE), ('Vox 52', 52, GREEN), ('UPN 2', 2, GOLD),
            ('PSOE 116', 116, RED), ('Others 48', 48, GREY)]
    cx = bx
    for _lab, seats, col in segs:
        sw = max(2, int(bw * seats / 350))
        cv.fill_rect(cx, sy + 6, sw, 16, col)
        cx += sw
    mx = bx + int(bw * 176 / 350)
    cv.vline(mx, sy + 2, 24, WHITE, 2)
    cv.text(bx, sy + 26, 'PP 132 · Vox 52 · UPN 2 · PSOE 116 · Others 48', 1, INK)
    cv.text(bx, sy + 36, '176 for a majority — right bloc 186', 1, RED)
    cv.text(bx, sy + 48, 'Sánchez concedes; Feijóo to be PM', 1, INK)
    ty = sy + 64
    for ln in cv.wrap(f['summary'], w - 16, 1):
        cv.text(px, ty, ln, 1, INK)
        ty += 9
    cv.text(px, ty + 2, 'Source: ' + f['source'], 1, GREY)


def draw_card(cv, x, y, w, h, f):
    cv.fill_rect(x, y, w, h, WHITE)
    cv.rect(x, y, w, h, INK, 1)
    px, py = x + 6, y + 5
    num_badge(cv, px, py, f['n'])
    cv.text(px + 20, py + 4, f['place'], 1, INK)
    bw = len(f['badge']) * 6 + 8
    badge_chip(cv, x + w - 6 - bw, py + 2, f['badge'])
    sy = py + 18
    SCENES[f['scene']](cv, px, sy, w - 12, 26)
    hy = sy + 30
    hl = cv.wrap(f['headline'], w - 12, 2)
    for ln in hl[:2]:
        cv.text(px, hy, ln, 2, INK)
        hy += 15
    max_sum = 3 if len(hl) <= 2 else 2
    for ln in cv.wrap(f['summary'], w - 12, 1)[:max_sum]:
        cv.text(px, hy, ln, 1, GREY)
        hy += 9
    cv.text(px, hy + 1, f['source'], 1, GREY)


def draw_page():
    cv = Canvas(W, H)
    total = len(FEATURES) + len(ALSO)
    rc = region_counts()
    regions = sorted(rc.items(), key=lambda kv: -kv[1])
    pills = ' · '.join('%s %d' % (k.upper(), v) for k, v in regions)
    y = 0
    # top strip
    cv.fill_rect(0, y, W, 20, NAVY)
    cv.text(M, y + 7, 'THE WORLD IN ONE DAY', 1, WHITE)
    mid = '%d STORIES · %d REGIONS · %d FIELDS' % (total, len(rc), field_count())
    cv.text_center(0, y + 7, W, mid, 1, WHITE)
    right = 'ALL HAPPENED OR FIRST REPORTED SUN 29 NOV 2026'
    cv.text(W - M - cv.text_w(right, 1), y + 7, right, 1, WHITE)
    y = 26
    # headline
    cv.text_center(0, y, W, 'Sunday 29 November 2026', 5, INK)
    y += 38
    cv.text_center(0, y, W, "Spain's right wins 186 · Two tankers mined in Hormuz · Zelensky offers ceasefire", 2, RED)
    y += 22
    # stat strip
    stats = [('186', 'SEATS, RIGHT BLOC'), ('2', 'TANKERS MINED, CLAIM'),
             ('140', 'DRONES AT UKRAINE'), ('11', 'MINERS KILLED, KOHLU'),
             ('54.3%', 'SWISS YES, ARMS VOTE'), ('2–1', 'ITALY WIN DAVIS CUP')]
    sw = (W - 2 * M - 5 * 8) // 6
    for i, (num, lab) in enumerate(stats):
        bx = M + i * (sw + 8)
        cv.fill_rect(bx, y, sw, 48, LIGHT)
        cv.rect(bx, y, sw, 48, INK, 1)
        cv.text_center(bx, y + 6, sw, num, 4, NAVY)
        cv.text_center(bx, y + 36, sw, lab, 1, INK)
    y += 50
    cv.text_center(0, y, W, pills, 1, INK)
    y += 14
    # lead row: Spain feature + map
    lead_h = 156
    draw_lead(cv, M, y, 556, lead_h, FEATURES[0])
    mx = M + 556 + 10
    mw = W - M - mx
    cv.fill_rect(mx, y, mw, lead_h, WHITE)
    cv.rect(mx, y, mw, lead_h, INK, 1)
    cv.text(mx + 8, y + 7, 'WHERE IT HAPPENED — pins = picture numbers', 1, INK)
    draw_map(cv, mx + 8, y + 22, mw - 16, 104, MAP_PINS)
    ly = y + 130
    cv.text(mx + 8, ly, '1 Madrid · 2 Hormuz · 3 Kyiv · 4 Inner Mongolia · 5 Bern · 6 Kohlu', 1, GREY)
    cv.text(mx + 8, ly + 9, '7 W. Kordofan · 8 Crete · 9 Bologna · 10 Cape Canaveral · 11 Quito', 1, GREY)
    cv.text(mx + 8, ly + 18, '12 Taipei · 13 Jerusalem · 14 Tirana', 1, GREY)
    y += lead_h + 8
    # feature cards 2..14
    cw = (W - 2 * M - 3 * 10) // 4
    ch = 120
    for i, f in enumerate(FEATURES[1:]):
        r, c = divmod(i, 4)
        draw_card(cv, M + c * (cw + 10), y + r * (ch + 8), cw, ch, f)
    y += 4 * ch + 3 * 8 + 8
    # ALSO list
    cv.text(M, y, 'ALSO ON SUNDAY 29 NOVEMBER — %d MORE STORIES' % len(ALSO), 1, INK)
    cv.hline(M, y + 11, W - 2 * M, INK, 1)
    y += 16
    aw = (W - 2 * M - 3 * 10) // 4
    for i, (txt, _rg, _fd, src) in enumerate(ALSO):
        r, c = divmod(i, 4)
        ix = M + c * (aw + 10)
        iy = y + r * 18
        item = '%d. %s (%s)' % (15 + i, txt, src)
        lines = cv.wrap(item, aw, 1)
        cv.text(ix, iy, lines[0], 1, INK)
        if len(lines) > 1:
            cv.text(ix, iy + 8, lines[1], 1, INK)
    y += 8 * 18 + 6
    # footer
    cv.fill_rect(M, y, W - 2 * M, 1, RED)
    cv.text(M, y + 4, 'DATE CHECK — LEFT OUT, FROM AN EARLIER DAY: Sat 28 Myanmar air strikes · LA quake · Falklands ruling · Fri 27 US Air Force cloud breach', 1, RED)
    cv.text(M, y + 13, 'NOT YET ON SUNDAY: Mon 30 third Hormuz tanker claim · Duterte trial · Spain\u2019s new government — parliament meets 23 Dec', 1, INK)
    y += 22
    cv.text(M, y, 'OFFICIAL authority\u2019s word · CONFIRMED 2+ outlets · REPORTED one outlet · CLAIM one side, unverified · Scenes are drawn illustrations, not photographs.', 1, GREY)
    y += 8
    return cv, y


def main():
    cv, used_y = draw_page()
    assert used_y <= H, 'layout overflow: %d > %d' % (used_y, H)
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR')
    if not outdir:
        outdir = '/output' if os.path.isdir('/output') else 'out'
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, 'entry.png')
    data = cv.png_bytes()
    with open(path, 'wb') as fh:
        fh.write(data)
    os.chmod(path, 0o644)
    import sys
    print('wrote %s (%d bytes, %dx%d, layout ends y=%d)'
          % (path, len(data), W, H, used_y), file=sys.stderr)


if __name__ == '__main__':
    main()
