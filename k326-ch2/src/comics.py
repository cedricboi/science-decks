"""Original stick-figure comics for the pop-up edition. Each panel is its own SVG so strips
stack on a phone. Lettering uses the page's handwriting font."""
INK = "#1c1c28"
HAND = "'Patrick Hand','Comic Relief','Comic Sans MS',cursive"
PW, PH, G = 240, 200, 172          # panel size and ground line


def L(pts, w=2.3, c=INK, dash=None, fill="none"):
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{da}/>'


def C(x, y, r, fill="#fff", c=INK, w=2.3):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>'


def R(x, y, w, h, fill="#fff", c=INK, sw=2.3, rx=2):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>'


def say(x, y, lines, size=13.5, anchor="middle", c=INK):
    """Lettering. y is the baseline of the first line."""
    out = []
    for i, ln in enumerate(lines):
        out.append(f'<text class="lett" x="{x}" y="{y + i * 15}" font-family="{HAND}" font-size="{size}" text-anchor="{anchor}" fill="{c}">{ln}</text>')
    return "".join(out)


def tail(x1, y1, x2, y2):
    return L([(x1, y1), (x2, y2)], 1.2)


def fig(x, g=G, arms="down", acc=None, face=1, lean=0, h=1.0):
    """A stick person standing at x with feet on g. face: 1 looks right, -1 looks left."""
    o = []
    hip = (x, g - 26 * h)
    neck = (x + lean, g - 55 * h)
    head = (x + lean * 1.25, g - 65 * h)
    sh = (x + lean * 0.9, g - 50 * h)
    o.append(L([neck, hip]))
    o.append(L([(x - 8, g), hip, (x + 8, g)]))
    A = {
        "down": [[sh, (x - 9 + lean, g - 30 * h)], [sh, (x + 9 + lean, g - 30 * h)]],
        "up": [[sh, (x - 13 + lean, g - 74 * h)], [sh, (x + 13 + lean, g - 74 * h)]],
        "point": [[sh, (x - face * 8 + lean, g - 30 * h)], [sh, (x + face * 22 + lean, g - 52 * h)]],
        "chin": [[sh, (x - face * 8 + lean, g - 30 * h)], [sh, (x + face * 11 + lean, g - 44 * h), (x + face * 5 + lean, g - 57 * h)]],
        "hold": [[sh, (x + face * 9 + lean, g - 40 * h), (x + face * 17 + lean, g - 44 * h)], [sh, (x + face * 7 + lean, g - 36 * h), (x + face * 17 + lean, g - 40 * h)]],
        "shrug": [[sh, (x - 11 + lean, g - 44 * h), (x - 16 + lean, g - 56 * h)], [sh, (x + 11 + lean, g - 44 * h), (x + 16 + lean, g - 56 * h)]],
        "hips": [[sh, (x - 11 + lean, g - 40 * h), (x - 3, g - 30 * h)], [sh, (x + 11 + lean, g - 40 * h), (x + 3, g - 30 * h)]],
        "push": [[sh, (x + face * 20 + lean, g - 46 * h)], [sh, (x + face * 20 + lean, g - 40 * h)]],
    }[arms]
    for a in A:
        o.append(L(a))
    hx, hy = head
    o.append(C(hx, hy, 9.5))
    if acc == "bun":
        o.append(C(hx - face * 3, hy - 12, 4.2, INK))
    elif acc == "cap":
        o.append(f'<path d="M{hx - 10} {hy - 2} A10 10 0 0 1 {hx + 10} {hy - 2} Z" fill="{INK}"/>')
        o.append(L([(hx + face * 9, hy - 2), (hx + face * 17, hy - 2)], 2.6))
    elif acc == "spiky":
        for dx in (-6, -2, 2, 6):
            o.append(L([(hx + dx, hy - 8.5), (hx + dx * 1.5, hy - 15)], 1.8))
    elif acc == "pony":
        o.append(f'<path d="M{hx - face * 8} {hy - 5} q {-face * 9} 2 {-face * 8} 15" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    elif acc == "glasses":
        o.append(C(hx + face * 1.5 - 3.4, hy, 2.8, "none", INK, 1.4))
        o.append(C(hx + face * 1.5 + 3.4, hy, 2.8, "none", INK, 1.4))
    return "".join(o)


def panel(inner, w=PW, h=PH):
    return (f'<svg class="panel" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img">'
            f'<rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="3" fill="#fff" stroke="{INK}" stroke-width="2.6"/>{inner}</svg>')


def ground(w=PW):
    return L([(10, G), (w - 10, G)], 1.6)


def comic(key, panels, secret, wide=False, alt=""):
    cls = "comic wide" if wide else "comic"
    return (f'<figure class="{cls}" id="comic-{key}" aria-label="{alt}"><div class="strip">{"".join(panels)}</div>'
            f'<div class="flap secret"><button class="flap-lid" aria-expanded="false"><span>secret caption</span><i>lift the flap</i></button>'
            f'<div class="flap-under">{secret}</div></div></figure>')


# ------------------------------------------------------------------ 1 mission control
def c_control():
    def base():
        return ground() + R(18, G - 34, 44, 34) + R(26, G - 54, 28, 18) + C(32, G - 18, 2.5, INK) + C(42, G - 18, 2.5, INK) + C(52, G - 18, 2.5, INK)
    p1 = base() + fig(108, acc="bun", arms="hold") + R(121, G - 52, 12, 15, "#fff", INK, 1.6) + fig(184, acc="glasses", face=-1)
    p1 += say(96, 34, ["Thruster report", "says 4.2."]) + tail(100, 54, 106, 92) + say(190, 62, ["4.2 what?"]) + tail(188, 68, 185, 94)
    p2 = base() + fig(108, acc="bun", arms="shrug") + fig(184, acc="glasses", face=-1, arms="chin")
    p2 += say(100, 30, ["It is a number.", "Numbers are good."]) + tail(104, 50, 107, 92) + say(190, 78, ["..."], 18)
    p3 = ground() + fig(70, acc="bun") + fig(120, acc="glasses", face=-1, arms="up")
    p3 += R(150, 26, 76, 60, "#1c1c28") + C(204, 60, 14, "#c9623a", "#c9623a") + L([(158, 36), (172, 38), (186, 46), (196, 55)], 1.6, "#fff", "3 3")
    for dx, dy in ((-7, -5), (-9, 1), (-3, -9)):
        p3 += L([(196, 55), (196 + dx, 55 + dy)], 1.6, "#ffd84d")
    p3 += say(74, 40, ["It was a very", "expensive 4.2."]) + tail(72, 60, 71, 94)
    return comic("control", [panel(p1), panel(p2), panel(p3)],
                 "The unit was the pound-force second. Nobody wrote it down. The spacecraft found out the hard way.",
                 alt="Three panels in mission control. A thruster report says 4.2 with no unit. The spacecraft is lost.")


# ------------------------------------------------------------------ 2 the recipe
def c_recipe():
    def table():
        return ground() + L([(86, G - 30), (156, G - 30)], 2.6) + L([(92, G - 30), (92, G)]) + L([(150, G - 30), (150, G)])
    bowl = f'<path d="M108 {G - 42} q 13 16 26 0 Z" fill="#fff" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>'
    p1 = table() + bowl + fig(54, acc="cap", arms="point") + fig(192, acc="pony", face=-1, arms="hold") + R(166, G - 52, 11, 14, "#fff", INK, 1.6)
    p1 += say(176, 30, ["The recipe says", "add 2 of salt."]) + tail(184, 50, 190, 92) + say(52, 62, ["2 what?"]) + tail(54, 68, 55, 94)
    p2 = table() + bowl + fig(54, acc="cap", arms="hips") + fig(192, acc="pony", face=-1, arms="shrug")
    p2 += say(172, 34, ["It does not say.", "I used cups."]) + tail(184, 54, 190, 92)
    cake = R(104, G - 56, 34, 26, "#f6d58a") + L([(104, G - 46), (138, G - 46)], 1.6) + L([(121, G - 56), (121, G - 64)], 1.6) + C(121, G - 67, 2, "#e5383b", "#e5383b")
    p3 = table() + cake + fig(54, acc="cap", arms="chin") + fig(192, acc="pony", face=-1)
    p3 += say(62, 34, ["I can taste the", "missing unit."]) + tail(58, 54, 56, 94)
    return comic("recipe", [panel(p1), panel(p2), panel(p3)],
                 "Two teaspoons of salt is about 12 g. Two cups is about 550 g. The number was right. The cake was not.",
                 alt="Three panels. A recipe says add 2 of salt. The cook used cups. The cake is ruined.")


# ------------------------------------------------------------------ 3 the 30 km pizza
def c_pizza():
    w = 480
    o = L([(10, G), (150, G)], 1.6)
    o += f'<path d="M150 {G + 10} Q170 96 478 44 L478 {G + 24} Q300 {G + 26} 150 {G + 10} Z" fill="#f6d58a" stroke="{INK}" stroke-width="2.6" stroke-linejoin="round"/>'
    o += f'<path d="M166 {G + 8} Q186 108 478 60" fill="none" stroke="#c98a3a" stroke-width="7" stroke-linecap="round"/>'
    for (px, py, pr) in ((226, 150, 11), (290, 122, 9), (342, 158, 12), (400, 106, 8), (430, 166, 12), (364, 88, 6), (268, 176, 9)):
        o += f'<ellipse cx="{px}" cy="{py}" rx="{pr}" ry="{pr * 0.5:.1f}" fill="#d8573a" stroke="{INK}" stroke-width="1.8"/>'
    o += R(14, G - 78, 46, 78) + f'<path d="M8 {G - 76} L37 {G - 106} L66 {G - 76} Z" fill="#fff" stroke="{INK}" stroke-width="2.3" stroke-linejoin="round"/>' + R(30, G - 44, 18, 44)
    o += fig(86, acc="spiky", arms="chin") + fig(128, acc="cap", face=-1, arms="hold") + R(100, G - 54, 11, 15, "#fff", INK, 1.6)
    o += say(84, 30, ["I ordered", "the 30 cm."]) + tail(86, 50, 87, 94)
    o += say(226, 26, ["The app said 30 km.", "I do not ask questions."]) + tail(160, 48, 132, 92)
    return comic("pizza", [panel(o, w)],
                 "Area grows with the square of the width. This pizza has 10 000 000 000 times the area of the one he paid for. Best deal in history.",
                 wide=True, alt="A delivery rider stands beside a pizza that stretches to the horizon. The customer ordered 30 centimetres.")


# ------------------------------------------------------------------ 4 the rice estimate
def c_rice():
    def table():
        return ground() + L([(70, G - 30), (170, G - 30)], 2.6) + L([(78, G - 30), (78, G)]) + L([(162, G - 30), (162, G)])
    def plate(x, full=True):
        s = f'<ellipse cx="{x}" cy="{G - 33}" rx="15" ry="4" fill="#fff" stroke="{INK}" stroke-width="2"/>'
        if full:
            s += f'<path d="M{x - 11} {G - 34} q 11 -15 22 0 Z" fill="#fff" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/>'
        return s
    p1 = table() + plate(98) + plate(142) + fig(44, acc="glasses", arms="point") + fig(198, acc="spiky", face=-1)
    p1 += say(70, 30, ["50 grains a spoon,", "40 spoons a plate..."]) + tail(54, 50, 46, 92)
    p2 = table() + plate(98) + plate(142, False) + fig(44, acc="glasses", arms="up") + fig(198, acc="spiky", face=-1, arms="hold")
    p2 += say(112, 26, ["About 2000 grains.", "Order of magnitude: 10³."]) + tail(62, 46, 48, 90)
    p3 = table() + plate(98) + plate(142, False) + fig(44, acc="glasses") + fig(198, acc="spiky", face=-1, arms="hips")
    p3 += say(166, 24, ["Order of magnitude", "of my lunch", "remaining: zero."]) + tail(192, 60, 196, 92)
    return comic("rice", [panel(p1), panel(p2), panel(p3)],
                 "Zero has no order of magnitude, because no power of ten is ever zero. He knows. He is also no longer hungry.",
                 alt="Three panels. One student estimates the grains of rice on a plate. The other has finished eating.")


# ------------------------------------------------------------------ 5 micrometer on the pitch
def c_pitch():
    w = 480
    o = L([(10, G), (w - 10, G)], 1.6) + L([(20, G + 14), (460, G - 34)], 1.4, "#9aa3b2")
    o += L([(404, G - 40), (404, G - 70), (444, G - 74), (444, G - 44)], 2.3)
    # kneeling person with a micrometer
    o += L([(84, G - 34), (62, G - 14)]) + L([(62, G - 14), (80, G), (58, G)]) + L([(62, G - 14), (44, G - 2), (30, G)])
    o += C(92, G - 44, 9.5) + L([(80, G - 30), (96, G - 14), (110, G - 6)]) + L([(80, G - 30), (100, G - 20), (114, G - 12)])
    mx, my = 116, G - 8
    o += f'<path d="M{mx} {my - 5} L{mx} {my + 6} L{mx + 14} {my + 6} L{mx + 14} {my - 5}" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>'
    o += L([(mx + 1, my - 2), (mx + 4, my - 2)], 2.6) + L([(mx + 7, my - 2), (mx + 14, my - 2)], 1.8)
    o += R(mx + 15, my - 5, 9, 6, "#fff", INK, 1.6, 1) + R(mx + 24, my - 6, 9, 8, "#ffd84d", INK, 1.6, 1.5)
    for i in range(4):
        o += L([(26 + i * 5, G + 8), (26 + i * 5, G + 17)], 1.6)
    o += fig(250, acc="bun", face=-1, arms="hips") + C(272, G - 30, 6, "#ffd84d", INK, 2) + L([(272, G - 24), (280, G - 24)], 2)
    o += say(140, 76, ["Only 3996", "more to go."]) + tail(118, 96, 100, 122)
    o += say(290, 50, ["I have a", "measuring tape."]) + tail(270, 70, 256, 96)
    return comic("pitch", [panel(o, w)],
                 "A micrometer opens to 25 mm. A football field is 100 m long. That is 4000 measurements. At one every 10 seconds he will finish in about 11 hours.",
                 wide=True, alt="A student measures a football field with a micrometer screw gauge. A friend holds a measuring tape.")


# ------------------------------------------------------------------ 6 the stopwatch
def c_watch():
    p1 = ground() + fig(78, acc="cap", arms="hold") + C(98, G - 42, 5.5, "#ffd84d", INK, 2) + fig(184, acc="pony", face=-1)
    p1 += say(104, 26, ["I timed the fall three", "times: 0.38 s, 0.52 s", "and 0.29 s."]) + tail(86, 62, 80, 92)
    p2 = ground() + fig(78, acc="cap", arms="hips") + fig(184, acc="pony", face=-1, arms="chin")
    p2 += say(168, 28, ["So gravity keeps", "changing its mind?"]) + tail(180, 48, 183, 92) + say(60, 84, ["No. I do."]) + tail(66, 88, 72, 98)
    return comic("watch", [panel(p1), panel(p2)],
                 "The ball took 0.40 s every single time. The thumb did not.",
                 alt="Two panels. A student gets three different times for the same falling ball.")


# ------------------------------------------------------------------ 7 only scalars
def c_scalar():
    p1 = ground() + fig(72, acc="spiky", arms="shrug") + fig(180, acc="glasses", face=-1)
    p1 += say(74, 36, ["Where is the", "bubble tea shop?"]) + tail(72, 56, 72, 92) + say(186, 66, ["300 m."]) + tail(184, 72, 182, 94)
    p2 = ground() + fig(72, acc="spiky", arms="point") + fig(180, acc="glasses", face=-1, arms="hips")
    p2 += say(64, 62, ["Which way?"]) + tail(66, 68, 70, 94) + say(176, 36, ["Sorry. I only", "do scalars."]) + tail(180, 56, 181, 92)
    return comic("scalar", [panel(p1), panel(p2)],
                 "A scalar answer to a vector question. Accurate, confident and no help at all.",
                 alt="Two panels. Asked the way to a shop, a student answers only 300 metres.")


# ------------------------------------------------------------------ 8 equal and opposite
def c_crate():
    w = 480
    o = L([(10, G), (w - 10, G)], 1.6)
    cx, cw, ch = 206, 68, 62
    o += R(cx, G - ch, cw, ch, "#f6d58a") + L([(cx, G - ch), (cx + cw, G)], 1.6) + L([(cx + cw, G - ch), (cx, G)], 1.6)
    # left pusher
    o += L([(158, G - 30), (186, G - 56)]) + C(194, G - 66, 9.5) + L([(184, G - 54), (206, G - 52)]) + L([(184, G - 54), (206, G - 44)])
    o += L([(158, G - 30), (132, G)]) + L([(158, G - 30), (176, G - 14), (166, G)])
    o += L([(190, G - 76), (192, G - 84)], 1.8) + L([(196, G - 76), (200, G - 83)], 1.8)
    # right pusher
    o += L([(322, G - 30), (294, G - 56)]) + C(286, G - 66, 9.5) + C(290, G - 78, 4.2, INK) + L([(296, G - 54), (274, G - 52)]) + L([(296, G - 54), (274, G - 44)])
    o += L([(322, G - 30), (348, G)]) + L([(322, G - 30), (304, G - 14), (314, G)])
    for sx in (176, 304):
        o += f'<path d="M{sx} {G - 88} q -3 6 0 8 q 3 -2 0 -8 Z" fill="#9fd3e6" stroke="{INK}" stroke-width="1.2"/>'
    o += L([(60, 40), (150, 40)], 4, "#2456e6") + f'<polygon points="164,40 148,32 148,48" fill="#2456e6"/>' + say(104, 30, ["500 N"], 15, "middle", "#2456e6")
    o += L([(420, 40), (330, 40)], 4, "#e5383b") + f'<polygon points="316,40 332,32 332,48" fill="#e5383b"/>' + say(376, 30, ["500 N"], 15, "middle", "#e5383b")
    o += say(240, 24, ["Individually,", "we are both doing", "excellent work."]) + tail(226, 60, 202, 96)
    return comic("crate", [panel(o, w)],
                 "Resultant force: 0 N. Distance moved: 0 m. Effort: maximum. This is why direction matters.",
                 wide=True, alt="Two students push a crate from opposite sides with 500 newtons each. The crate does not move.")


# ------------------------------------------------------------------ 9 the metre committee
def c_metre():
    def tbl():
        return ground() + L([(60, G - 30), (180, G - 30)], 2.6) + L([(68, G - 30), (68, G)]) + L([(172, G - 30), (172, G)])
    p1 = tbl() + fig(40, acc="glasses", arms="point") + fig(204, acc="bun", face=-1) + C(120, G - 44, 13, "#cfe3ff") + L([(108, G - 44), (132, G - 44)], 1.2) + L([(120, G - 57), (120, G - 31)], 1.2)
    p1 += say(78, 28, ["The metre is a tiny", "fraction of the Earth."]) + tail(52, 48, 42, 92) + say(196, 72, ["Hard to carry."]) + tail(200, 78, 203, 94)
    p2 = tbl() + fig(40, acc="glasses", arms="hold") + fig(204, acc="bun", face=-1, arms="chin") + R(84, G - 37, 72, 7, "#d9dde4")
    p2 += say(74, 28, ["Fine. The metre", "is this metal bar."]) + tail(50, 48, 42, 92) + say(190, 62, ["What if someone", "scratches it?"]) + tail(200, 82, 203, 94)
    p3 = tbl() + fig(40, acc="glasses", arms="up") + fig(204, acc="bun", face=-1, arms="hips")
    for k in range(5):
        p3 += L([(92 + k * 12, G - 44), (98 + k * 12, G - 44)], 2.6, "#ffb000")
    p3 += say(86, 26, ["The metre is how far", "light goes in a moment."]) + tail(52, 46, 42, 88) + say(184, 66, ["Try scratching", "that."]) + tail(200, 86, 203, 94)
    return comic("metre", [panel(p1), panel(p2), panel(p3)],
                 "Light in a vacuum travels 299 792 458 m every second, everywhere, for free. It has never once been dropped.",
                 alt="Three panels. Scientists define the metre by the Earth, then by a metal bar, then by the speed of light.")


# ------------------------------------------------------------------ 10 standard form
def c_savings():
    p1 = ground() + fig(72, acc="spiky", arms="hips") + fig(180, acc="pony", face=-1)
    p1 += say(84, 30, ["My savings are", "4 \u00d7 10\u2070 dollars."]) + tail(76, 50, 73, 92)
    p2 = ground() + fig(72, acc="spiky", arms="shrug") + fig(180, acc="pony", face=-1, arms="chin")
    p2 += say(176, 34, ["So... four dollars."]) + tail(180, 40, 182, 92) + say(74, 62, ["It sounds better", "in standard form."]) + tail(72, 82, 72, 94)
    return comic("savings", [panel(p1), panel(p2)],
                 "Any number to the power of zero is 1, so 4 \u00d7 10\u2070 is exactly 4. Standard form is honest. It is just good at sounding impressive.",
                 alt="Two panels. A student says his savings are four times ten to the power zero dollars.")


# ------------------------------------------------------------------ 11 parallax
def c_parallax():
    def rule():
        s = ground() + R(70, G - 40, 100, 9, "#f3d9a4")
        for k in range(11):
            s += L([(75 + k * 9, G - 40), (75 + k * 9, G - 35)], 1.2)
        return s + R(84, G - 31, 46, 31, "#cfe3ff")
    p1 = rule() + fig(34, acc="cap", arms="point", lean=6) + fig(210, acc="pony", face=-1, arms="point", lean=-6)
    p1 += say(52, 44, ["It is 12.0 cm."]) + tail(44, 50, 40, 92) + say(190, 44, ["It is 12.8 cm."]) + tail(200, 50, 206, 92)
    p2 = rule() + fig(34, acc="cap", arms="hips") + fig(210, acc="pony", face=-1, arms="hips")
    p2 += say(120, 40, ["12.0!      12.8!", "12.0!      12.8!"], 15)
    p3 = rule() + fig(34, acc="cap") + fig(210, acc="pony", face=-1) + fig(130, G - 40, acc="glasses", arms="hips", h=0.72)
    p3 += say(132, 30, ["It is 12.4 cm. You are", "both standing wrong."]) + tail(130, 50, 130, 76)
    return comic("parallax", [panel(p1), panel(p2), panel(p3)],
                 "Parallax error is the only measuring mistake you can fix by moving your head. The third student is standing on the bench, which is a different mistake.",
                 alt="Three panels. Two students read different values from the same rule. A third reads it from directly above.")


COMICS = {"metre": c_metre, "savings": c_savings, "parallax": c_parallax, "control": c_control, "recipe": c_recipe, "pizza": c_pizza, "rice": c_rice,
          "pitch": c_pitch, "watch": c_watch, "scalar": c_scalar, "crate": c_crate}

if __name__ == "__main__":
    import pathlib, sys
    out = pathlib.Path(sys.argv[1]); out.mkdir(exist_ok=True)
    css = ".strip{display:flex;gap:8px;margin:10px} .panel{height:300px} body{font-family:sans-serif}"
    (out / "comics.html").write_text("<style>" + css + "</style>" + "".join(f() for f in COMICS.values()))


# ====================================================================== art prompts for an image AI
# The teacher generates the art elsewhere (ChatGPT) from these prompts. Art is text-free: the page
# adds the lettering afterwards, so no letter or number in a comic is ever left to an image model.
STYLE = ("Minimalist black-and-white stick-figure webcomic panel. Hand-drawn black ink lines of even, medium weight on a pure white background. "
         "Every person is a simple stick figure: a plain circle for a head with no face, one line for the body, single lines for arms and legs. "
         "Each person is told apart by one feature only, listed below. Props are simple outline drawings with flat colour only where stated. "
         "No shading, no gradients, no texture, no background scenery beyond what is listed, no panel border.")
RULES = ("Layout: the person on the left stands one quarter of the way across the image and the person on the right stands three quarters of the way across. "
         "All heads are below the middle of the image, and everyone stands on one thin horizontal ground line near the bottom. "
         "The top 45% of the image is completely empty white space, because the lettering is added later. "
         "Do not draw any text, letters, numbers, speech bubbles, captions, labels or signature anywhere.")
CAST = {"bun": "a stick figure with a small round hair bun on top of the head", "cap": "a stick figure wearing a baseball cap with the brim pointing forward",
        "specs": "a stick figure wearing round glasses", "spike": "a stick figure with short spiky hair", "pony": "a stick figure with a ponytail"}
# comic key, panel number, cast, scene, lettering the page adds (left, right or centre)
ART = [
 ("control", 1, ["bun", "specs"], "A space mission control room. At the far left edge, a small control desk with one monitor and three round buttons. The person with the hair bun stands on the left holding a single sheet of paper and looking at the other person. The person with glasses stands on the right, arms by the sides.", [("left", "Thruster report says 4.2."), ("right", "4.2 what?")]),
 ("control", 2, ["bun", "specs"], "The same control room and desk as before. The person with the hair bun, on the left, shrugs with both hands raised and elbows out. The person with glasses, on the right, has one hand on the chin, thinking.", [("left", "It is a number. Numbers are good."), ("right", "...")]),
 ("control", 3, ["bun", "specs"], "The person with the hair bun stands still at the left. Beside them the person with glasses has both arms thrown up in alarm. On the right side of the image, at head height, a dark navy wall screen shows an orange planet and a white dotted path curving into the planet, ending in a small yellow burst. The screen is the only coloured object.", [("left", "It was a very expensive 4.2.")]),
 ("recipe", 1, ["cap", "pony"], "A kitchen. A plain table in the centre with a mixing bowl on it. The person with the cap, on the left, points at the bowl. The person with the ponytail, on the right, holds a small recipe card.", [("left", "2 what?"), ("right", "The recipe says add 2 of salt.")]),
 ("recipe", 2, ["cap", "pony"], "The same kitchen table and mixing bowl. The person with the cap, on the left, stands with hands on hips. The person with the ponytail, on the right, shrugs with both hands raised.", [("right", "It does not say. I used cups.")]),
 ("recipe", 3, ["cap", "pony"], "The same kitchen table. On it now sits a small square cake, pale yellow, with one red candle. The person with the cap, on the left, has one hand on the chin and leans slightly away from the cake. The person with the ponytail, on the right, stands still.", [("left", "I can taste the missing unit.")]),
 ("pizza", 1, ["spike", "cap"], "Outdoors. At the far left, a small simple house with a door. The person with spiky hair stands at the door with one hand on the chin. Next to them the person with the cap, a delivery rider, holds out a small receipt. Starting just to the right of the two people, an absurdly enormous pizza lies flat on the ground and fills the right two thirds of the image, stretching away to the horizon and off the right edge. The pizza is pale yellow with an orange-brown crust and red pepperoni slices. Both people are in the left third of the image.", [("left", "I ordered the 30 cm."), ("right", "The app said 30 km. I do not ask questions.")]),
 ("rice", 1, ["specs", "spike"], "A canteen table in the centre with two plates, each heaped with white rice. The person with glasses, on the left, points at the nearer plate. The person with spiky hair, on the right, stands with arms by the sides.", [("left", "50 grains a spoon, 40 spoons a plate...")]),
 ("rice", 2, ["specs", "spike"], "The same canteen table. The plate on the left is still heaped with rice. The plate on the right is now empty. The person with glasses, on the left, raises both arms in triumph. The person with spiky hair, on the right, holds a spoon.", [("left", "About 2000 grains. Order of magnitude: 10³.")]),
 ("rice", 3, ["specs", "spike"], "The same canteen table, left plate heaped with rice, right plate empty. The person with glasses, on the left, stands still. The person with spiky hair, on the right, stands with hands on hips.", [("right", "Order of magnitude of my lunch remaining: zero.")]),
 ("pitch", 1, ["spike", "bun"], "A football field seen from the side: one horizontal ground line, a long white touchline, and a small goal far away at the right edge. The person with spiky hair kneels on the ground at the left, holding a tiny micrometer screw gauge (a small C-shaped metal frame with a yellow thimble) against the touchline. Four short tally marks are scratched on the ground behind them. The person with the hair bun stands in the middle of the image with one hand on a hip, holding a rolled-up yellow measuring tape in the other hand.", [("left", "Only 3996 more to go."), ("right", "I have a measuring tape.")]),
 ("watch", 1, ["cap", "pony"], "An empty room. The person with the cap, on the left, holds a small round yellow stopwatch in front of them. The person with the ponytail, on the right, stands with arms by the sides.", [("left", "I timed the fall three times: 0.38 s, 0.52 s and 0.29 s.")]),
 ("watch", 2, ["cap", "pony"], "The same empty room. The person with the cap, on the left, stands with hands on hips. The person with the ponytail, on the right, has one hand on the chin.", [("right", "So gravity keeps changing its mind?"), ("left", "No. I do.")]),
 ("scalar", 1, ["spike", "specs"], "A plain street with only a ground line. The person with spiky hair, on the left, shrugs with both hands raised. The person with glasses, on the right, stands with arms by the sides.", [("left", "Where is the bubble tea shop?"), ("right", "300 m.")]),
 ("scalar", 2, ["spike", "specs"], "The same plain street. The person with spiky hair, on the left, points to the right with one arm. The person with glasses, on the right, stands with hands on hips.", [("left", "Which way?"), ("right", "Sorry. I only do scalars.")]),
 ("crate", 1, ["spike", "bun"], "A large wooden crate, pale tan with a cross of planks on its front, sits on the ground in the exact centre. The person with spiky hair pushes on its left side, leaning hard to the right with both hands on the crate. The person with the hair bun pushes on its right side, leaning hard to the left with both hands on the crate. Both have small sweat drops near their heads. The crate is not moving. Higher up, above the person on the left, one thick blue arrow points to the right. Above the person on the right, one thick red arrow of exactly the same length points to the left. The arrows have no labels. For this panel the space between the two arrows, at the top centre, is left empty for lettering.", [("centre", "Individually, we are both doing excellent work."), ("left", "500 N (label above the blue arrow)"), ("right", "500 N (label above the red arrow)")]),
 ("metre", 1, ["specs", "bun"], "A meeting room with a plain table in the centre. On the table sits a small blue globe of the Earth. The person with glasses, on the left, points at the globe. The person with the hair bun, on the right, stands with arms by the sides.", [("left", "The metre is a tiny fraction of the Earth."), ("right", "Hard to carry.")]),
 ("metre", 2, ["specs", "bun"], "The same table. On it now lies a short, plain, light grey metal bar. The person with glasses, on the left, holds both hands out towards the bar. The person with the hair bun, on the right, has one hand on the chin.", [("left", "Fine. The metre is this metal bar."), ("right", "What if someone scratches it?")]),
 ("metre", 3, ["specs", "bun"], "The same table, now empty. Just above the table a horizontal dashed beam of orange light crosses from left to right. The person with glasses, on the left, raises both arms in triumph. The person with the hair bun, on the right, stands with hands on hips.", [("left", "The metre is how far light goes in a moment."), ("right", "Try scratching that.")]),
 ("savings", 1, ["spike", "pony"], "A school corridor with only a ground line. The person with spiky hair, on the left, stands proudly with hands on hips. The person with the ponytail, on the right, stands with arms by the sides.", [("left", "My savings are 4 × 10⁰ dollars.")]),
 ("savings", 2, ["spike", "pony"], "The same corridor. The person with spiky hair, on the left, shrugs with both hands raised. The person with the ponytail, on the right, has one hand on the chin.", [("right", "So... four dollars."), ("left", "It sounds better in standard form.")]),
 ("parallax", 1, ["cap", "pony"], "A laboratory bench in the centre: a pale blue block with a wooden rule lying flat across its top. The rule has plain tick marks and no numbers. The person with the cap, on the left, leans towards the rule and points at it. The person with the ponytail, on the right, leans towards the rule from the other side and points at it.", [("left", "It is 12.0 cm."), ("right", "It is 12.8 cm.")]),
 ("parallax", 2, ["cap", "pony"], "The same bench, block and rule. The person with the cap, on the left, and the person with the ponytail, on the right, face each other with hands on hips, arguing.", [("centre", "12.0! 12.8! 12.0! 12.8!")]),
 ("parallax", 3, ["cap", "pony", "specs"], "The same bench, block and rule. A third person, with glasses, now stands on top of the bench in the centre, hands on hips, looking straight down at the rule. The person with the cap, on the left, and the person with the ponytail, on the right, both look up at the person on the bench. For this panel the head of the person on the bench may reach the middle of the image, and the top 35% stays empty.", [("centre", "It is 12.4 cm. You are both standing wrong.")]),
]

def art_prompts():
    out = []
    for key, n, cast, scene, lett in ART:
        name = f"comic-{key}-{n}.png"
        people = "\n".join(f"- {CAST[c]}" for c in cast)
        text = (f"{STYLE}\n\nPeople in this panel:\n{people}\n\nScene: {scene}\n\n{RULES}\n\nSize: 1536 x 1024 pixels, landscape. Save the image as {name}.")
        check = [f"exactly {len(cast)} {'person' if len(cast) == 1 else 'people'}, each with the right feature and no face", "no text, numbers or speech bubbles anywhere", "top of the image is empty white", "every prop in the scene is present and nothing extra has been added"]
        out.append({"file": name, "prompt": text, "lettering": lett, "check": check})
    return out

def art_markdown(chapter="Chapter 1"):
    P = art_prompts()
    L = [f"# {chapter} Comic Art Prompts", "", f"{len(P)} panels. Paste one prompt at a time into the image AI, in one conversation so the characters stay the same.",
         "The art has no text. The lettering listed under each prompt is added by the page afterwards, so it is always spelled correctly.",
         "Save each picture under the file name given, then send all of them back to Claude to be placed in the book.", ""]
    for p in P:
        L += [f"## {p['file']}", "", "```", p["prompt"], "```", "", "Lettering the page adds:"] + [f"- {side}: {t}" for side, t in p["lettering"]] + ["", "Check before you keep it:"] + [f"- [ ] {c}" for c in p["check"]] + [""]
    return "\n".join(L)

def art_html():
    import html
    P = art_prompts()
    rows = "".join(f'<div class="pr"><div class="prh"><b>{p["file"]}</b><button class="btn" data-copy="pr{i}">Copy</button></div>'
                   f'<textarea id="pr{i}" readonly rows="7" aria-label="Prompt for {p["file"]}">{html.escape(p["prompt"])}</textarea>'
                   f'<p class="note">Lettering added by the page: {html.escape("; ".join(side + ": " + t for side, t in p["lettering"]))}</p></div>' for i, p in enumerate(P))
    return (f'<details class="teacher"><summary>For the teacher: comic art prompts ({len(P)} panels)</summary>'
            '<p>The comic art in this chapter was drawn by an image AI from these prompts. The art has no text in it. The page adds the lettering on top, so every word and number stays correct. To redraw a panel, paste its prompt into the same conversation as the others, so the characters stay the same, and send the new picture to Claude under its file name.</p>'
            '<div class="sw"><button class="btn go" data-copy="all">Copy all prompts</button><span class="hand copied" aria-live="polite"></span></div>' + rows + '</details>')
