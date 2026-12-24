#!/usr/bin/env python3
"""draw-banner.py: the banner at the top of this profile, for a light page and a dark one.

    python3 scripts/draw-banner.py        # writes profile/assets/banner-light.svg and banner-dark.svg

The picture: a plain van stands in the bay. A roll of vinyl travels along a rail above it and lays twelve strips, one for
each repository here (STRIPS), while a squeegee smooths each one down. Then the roll parks and light passes over the wrap.
The van is nobody's: no make, no plate, no lettering, and the shop's logo is not drawn or copied.

Motion lives only inside @media (prefers-reduced-motion: no-preference). Outside it everything is finished, so a reader who
asked for less sees the wrapped van, still. The opening plays again every three minutes, by CSS alone. No script, no filter,
nothing loaded. The first banner is kept as banner-first-light.svg and banner-first-dark.svg, at the foot of the profile.
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "profile" / "assets"
STRIPS = 12
PERIOD, START, EACH = 180, 0.8, 0.55  # seconds: the whole turn, before the first strip, for one strip
X0, X1, TOP, FOOT, LEAN = 686, 1146, 54, 206, 20
W = (X1 - X0) / STRIPS
BODY = ("M712 196 Q700 196 700 184 V88 Q700 68 720 68 H972 Q990 68 1003 79 L1052 119 L1108 130 Q1130 135 1131 156 V186 "
        "Q1131 196 1121 196 Z")
LOOKS = {
    "light": dict(a="#fff7fb", b="#fce7f3", title="#3b0a24", sub="#9d174d", kicker="#0f766e", van="#ffffff", edge="#6b1a41",
                  glass="#3b0a24", door="#9d174d", tyre="#2a0a1b", hub="#fce7f3", steel="#9d174d", floor="#9d174d", gloss=".6"),
    "dark": dict(a="#0a0a0e", b="#1d1420", title="#ececf1", sub="#f2a9cd", kicker="#2dd4bf", van="#e9e6ee", edge="#fce7f3",
                 glass="#14101a", door="#ec4899", tyre="#050507", hub="#c9c4d2", steel="#d98bb3", floor="#ec4899", gloss=".5"),
}


def mix(a, b, t):
    a, b = ([int(h[i:i + 2], 16) for i in (1, 3, 5)] for h in (a, b))
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def hue(i):
    """Magenta to grape to violet-blue to teal, the shop's own colours, lighter and darker in turn so each strip can be counted."""
    stops = ("#ec4899", "#a855f7", "#6d7cf5", "#2dd4bf")
    t = i / (STRIPS - 1) * (len(stops) - 1)
    k = min(int(t), len(stops) - 2)
    c = mix(stops[k], stops[k + 1], t - k)
    return mix(c, "#ffffff", .14) if i % 2 else mix(c, "#3b0a24", .10)


def pc(seconds):
    return f"{seconds / PERIOD * 100:.3f}%"


def centre(i):
    return X0 + W * (i + .5)


def draw(look):
    c = LOOKS[look]
    end = START + STRIPS * EACH
    css, strips, curls = [], [], []
    for i in range(STRIPS):
        s, e = START + i * EACH, START + i * EACH + EACH * .82
        back = PERIOD - 4 + (STRIPS - 1 - i) * .22  # peeled again, last strip first, just before the next turn
        css.append(f"@keyframes v{i}{{0%,{pc(s)}{{stroke-dashoffset:101}}{pc(e)},{pc(back)}{{stroke-dashoffset:0}}{pc(back + .5)},to{{stroke-dashoffset:101}}}}")
        x = centre(i)
        strips.append(f'<path class="v v{i}" pathLength="100" d="M{x + LEAN:.1f} {TOP}L{x - LEAN:.1f} {FOOT}" stroke="{hue(i)}"/>')
        if i % 2 == 0:
            cx, cy = 722 + i * 33 + (8 if i % 4 else 0), 226
            css.append(f"@keyframes c{i}{{0%,{pc(e)}{{opacity:0;transform:translate(9px,-34px) rotate(-80deg)}}{pc(e + .12)}{{opacity:1}}"
                       f"{pc(e + .9)},{pc(PERIOD - 4)}{{opacity:1;transform:none}}{pc(PERIOD - 3.4)},to{{opacity:0;transform:none}}}}")
            curls.append(f'<path class="c c{i}" d="M{cx} {cy}q4-9 11-5t9-3" stroke="{hue(i)}"/>')
    # The roll parks at the right end of its rail, and the squeegee at the left of the van: both are drawn there.
    park, rest = 1160, (668, 198)
    roll = [f"0%{{transform:translateX({centre(0) + LEAN - park:.1f}px)}}"]
    squeegee = [f"0%,{pc(START - .35)}{{transform:none}}"]
    for i in range(STRIPS):
        s, x = START + i * EACH, centre(i)
        roll.append(f"{pc(s)},{pc(s + EACH * .82)}{{transform:translateX({x + LEAN - park:.1f}px)}}")
        squeegee.append(f"{pc(s)}{{transform:translate({x + LEAN - rest[0]:.1f}px,{66 - rest[1]}px) rotate(8deg)}}")
        squeegee.append(f"{pc(s + EACH * .82)}{{transform:translate({x - LEAN - rest[0]:.1f}px,{192 - rest[1]}px) rotate(8deg)}}")
    roll.append(f"{pc(end + .5)},{pc(PERIOD - 3)}{{transform:none}}to{{transform:translateX({centre(0) + LEAN - park:.1f}px)}}")
    squeegee.append(f"{pc(end + .9)},to{{transform:none}}")
    css.append("@keyframes roll{" + "".join(roll) + "}")
    css.append("@keyframes sq{" + "".join(squeegee) + "}")
    css.append(f"@keyframes lay{{0%,{pc(START)}{{transform:scaleX(0)}}{pc(end)},{pc(PERIOD - 3.4)}{{transform:none}}{pc(PERIOD - .6)},to{{transform:scaleX(0)}}}}")
    css.append("@keyframes gloss{0%,30%{transform:translateX(0)}78%,to{transform:translateX(640px)}}")
    css.append("@keyframes sway{from{transform:rotate(-5deg)}to{transform:rotate(6deg)}}")
    turns = "".join(f".v{i}{{animation-name:v{i}}}" for i in range(STRIPS)) + "".join(f".c{i}{{animation-name:c{i}}}" for i in range(0, STRIPS, 2))
    desc = (f"A plain van stands in a bay. A roll of vinyl on a rail lays {STRIPS} coloured strips over it, one for each repository, from magenta "
            "to grape to teal, and a squeegee smooths each one down. With reduced motion, the wrapped van shows at once and holds still.")
    font = "'Arial Black','Helvetica Neue',Helvetica,Arial,sans-serif"
    panels = "".join(f'<path d="M652 {y}H1184"/>' for y in (84, 118, 152, 186))
    wheel = "".join(f'<g transform="translate({x} 196)"><circle r="31" fill="{c["glass"]}"/><circle r="26" fill="{c["tyre"]}" stroke="{c["edge"]}" stroke-width="1.5"/>'
                    f'<circle r="13" fill="{c["hub"]}"/><path d="M0-11V11M-9.5-5.5L9.5 5.5M-9.5 5.5L9.5-5.5" stroke="{c["tyre"]}" stroke-width="2.6"/></g>' for x in (778, 1062))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="260" viewBox="0 0 1200 260" role="img" aria-labelledby="t d">
<title id="t">Taylor'd Wraps on GitHub</title>
<desc id="d">{desc}</desc>
<style>
.v{{fill:none;stroke-width:{W + .8:.1f};stroke-dasharray:101}}.c{{fill:none;stroke-width:3.4;stroke-linecap:round;transform-box:fill-box;transform-origin:center}}
.lay{{transform-box:fill-box;transform-origin:left}}.tail{{transform-box:fill-box;transform-origin:top}}.sq{{transform-box:fill-box;transform-origin:center}}
/* Motion only for readers who have not asked for less. Outside this block everything is in its finished state. */
@media (prefers-reduced-motion: no-preference) {{
.v,.c,.roll,.sq,.lay{{animation-duration:{PERIOD}s;animation-iteration-count:infinite;animation-timing-function:ease-in-out}}
{turns}.roll{{animation-name:roll}}.sq{{animation-name:sq}}.lay{{animation-name:lay}}
.gloss{{animation:gloss 9s steps(108) {end + 1:.1f}s infinite}}.tail{{animation:sway 3.5s steps(42) infinite alternate}}
}}
{"".join(css)}
</style>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{c['a']}"/><stop offset="1" stop-color="{c['b']}"/></linearGradient>
<linearGradient id="hot"><stop stop-color="#a855f7"/><stop offset=".5" stop-color="#ec4899"/><stop offset="1" stop-color="#2dd4bf"/></linearGradient>
<linearGradient id="shine"><stop stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity="{c['gloss']}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<linearGradient id="round" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff" stop-opacity=".34"/><stop offset=".3" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#3b0a24" stop-opacity=".34"/></linearGradient>
<clipPath id="card"><rect width="1200" height="260" rx="14"/></clipPath><clipPath id="van"><path d="{BODY}"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect width="1200" height="260" fill="url(#bg)"/>
<g stroke="{c['door']}" stroke-opacity=".17" stroke-width="1.5" fill="none"><path d="M652 226V50H1184V226"/>{panels}</g>
<rect x="640" y="226" width="560" height="22" fill="{c['floor']}" opacity=".10"/><path d="M640 226H1200" stroke="{c['floor']}" stroke-opacity=".45" stroke-width="1.5"/>
<ellipse cx="916" cy="225" rx="226" ry="6" fill="{c['tyre']}" opacity=".35"/>
<path d="{BODY}" fill="{c['van']}"/>
<g clip-path="url(#van)">
{"".join(strips)}
<rect x="690" y="60" width="450" height="140" fill="url(#round)"/>
<g transform="skewX(-14)"><rect class="gloss" x="586" y="60" width="96" height="140" fill="url(#shine)"/></g>
</g>
<path d="M944 82H970Q984 82 994 90L1031 121H944Z" fill="{c['glass']}"/><path d="M952 88H966L956 116H952Z" fill="#fff" opacity=".22"/>
<path d="M932 70V194M1040 124V160Q1040 166 1034 168M714 96H918" fill="none" stroke="{c['edge']}" stroke-opacity=".5" stroke-width="1.5"/><rect x="946" y="134" width="20" height="5" rx="2.5" fill="{c['edge']}" opacity=".75"/>
<path d="{BODY}" fill="none" stroke="{c['edge']}" stroke-width="2"/>
<rect x="1115" y="146" width="15" height="15" rx="5" fill="#fff3c4" stroke="{c['edge']}" stroke-width="1.5"/><rect x="699" y="112" width="7" height="24" rx="3" fill="#ec4899" stroke="{c['edge']}"/>
{wheel}
<g>{"".join(curls)}</g>
<path d="M652 30H1184" stroke="{c['steel']}" stroke-width="4" stroke-linecap="round"/>
<g class="roll"><path d="M1160 30V38" stroke="{c['steel']}" stroke-width="4"/><g class="tail"><path d="M1160 44C1156 52 1164 58 1159 66" fill="none" stroke="#ec4899" stroke-width="5"/></g><rect x="1137" y="35" width="46" height="17" rx="8.5" fill="url(#hot)" stroke="{c['edge']}" stroke-width="1.5"/><circle cx="1143" cy="43.5" r="3" fill="{c['hub']}"/></g>
<g class="sq"><path d="M650 200H686V206H650Z" fill="{c['title']}"/><path d="M654 190Q654 186 658 186H678Q682 186 682 190V200H654Z" fill="#2dd4bf" stroke="{c['edge']}" stroke-width="1.2"/></g>
<text x="56" y="56" font-family="'Helvetica Neue',Helvetica,Arial,sans-serif" font-size="15" font-weight="700" letter-spacing="1.5" fill="{c['kicker']}">THE SHOP'S HOME ON GITHUB</text>
<text x="54" y="118" font-family="{font}" font-size="56" font-weight="900" letter-spacing=".5" fill="{c['title']}">TAYLOR'D WRAPS</text>
<rect class="lay" x="56" y="136" width="520" height="8" rx="4" fill="url(#hot)"/>
<g font-family="'Helvetica Neue',Helvetica,Arial,sans-serif" fill="{c['sub']}"><text x="56" y="178" font-size="22">Something is coming: a home for the</text><text x="56" y="205" font-size="22">shop's pages, kept ready.</text>
<text x="56" y="233" font-size="15">Design, print, install, brand. Warminster, PA</text></g>
<g><rect y="248" width="300" height="12" fill="#9d174d"/><rect x="300" y="248" width="300" height="12" fill="#be185d"/><rect x="600" y="248" width="300" height="12" fill="#ec4899"/><rect x="900" y="248" width="300" height="12" fill="#fce7f3"/></g>
</g>
</svg>
'''


if __name__ == "__main__":
    for look in LOOKS:
        path = OUT / f"banner-{look}.svg"
        path.write_text(draw(look), encoding="utf-8")
        print(path.name, path.stat().st_size, "bytes")
