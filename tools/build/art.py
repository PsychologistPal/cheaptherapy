"""Draws the site's illustrations: the price-tag characters and their scenes. Run by build_all.py."""
import os
P, Y, W = "#0F2A52", "#7F97F5", "#FFFFFF"
SKY, CORAL, LILAC, MINT, PINK = "#7CC4EE", "#FF9478", "#A98BEF", "#4FBF95", "#F28DB2"
TINT = {"worry": "#CFE8F7", "together": "#FFD9CC", "hard": "#E2D8FB", "mind": "#CDECDD", "life": "#DCE3FF", "body": "#FBD5E3"}
STYLE = """<style>.bl{transform-box:fill-box;transform-origin:center;animation:bl 5.2s infinite}.bob{animation:bob 3.6s ease-in-out infinite alternate}.b2{animation-delay:-1.9s}.sway{transform-box:fill-box;transform-origin:50% 100%;animation:sway 4.5s ease-in-out infinite alternate}.drift{animation:drift 16s ease-in-out infinite alternate}.talk{transform-box:fill-box;transform-origin:20% 100%;animation:talk 7s infinite}.t2{transform-origin:80% 100%;animation-delay:-3.5s}@keyframes bl{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.1)}}@keyframes bob{to{transform:translateY(-5px)}}@keyframes sway{from{transform:rotate(-2.5deg)}to{transform:rotate(3deg)}}@keyframes drift{to{transform:translateX(46px)}}@keyframes talk{0%{transform:scale(0)}5%,46%{transform:scale(1)}51%,100%{transform:scale(0)}}@media(prefers-reduced-motion:reduce){*{animation:none!important}}</style>"""


def svg(w, h, inner):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{STYLE}{inner}</svg>'


def ln(d, c=P, w=7, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"{extra}/>'


EYES = {"open": '<g class="bl"><circle cx="-20" cy="-82" r="6"/><circle cx="20" cy="-82" r="6"/></g>',
        "side": '<g class="bl"><circle cx="-12" cy="-82" r="6"/><circle cx="27" cy="-82" r="6"/></g>',
        "left": '<g class="bl"><circle cx="-27" cy="-82" r="6"/><circle cx="12" cy="-82" r="6"/></g>',
        "up": '<g class="bl"><circle cx="-16" cy="-90" r="6"/><circle cx="23" cy="-90" r="6"/></g>',
        "calm": ln("M-28-82q8 8 16 0M12-82q8 8 16 0", w=5)}
MOUTH = {"smile": "M-12-62q12 13 24 0", "small": "M-7-60q7 6 14 0", "wavy": "M-16-58q5-8 10 0t10 0 10 0", "flat": "M-8-58h16", "sad": "M-9-55q9-9 18 0"}


def char(x, y, fill, eyes="open", mouth="smile", s=1, arms="", legs=True, face="", back="", cls="bob"):
    leg = ln("M-22 0v24h-9M22 0v24h9") if legs else ""
    return f"""<g transform="translate({x} {y}) scale({s})">{leg}<g class="{cls}">{back}{ln("M0-132c-16-22-4-40 8-30s2 24-8 30", w=4)}
<path d="M-28-150H28q6 0 10 4l18 22q4 5 4 12v98q0 14-14 14h-92q-14 0-14-14v-98q0-7 4-12l18-22q4-4 10-4z" fill="{fill}"/><circle cy="-130" r="7" fill="{P}"/>
<g fill="{W}" opacity=".38"><ellipse cx="-38" cy="-64" rx="9" ry="6"/><ellipse cx="38" cy="-64" rx="9" ry="6"/></g><g fill="{P}">{EYES[eyes]}</g>{ln(MOUTH[mouth], w=5)}{face}{arms}</g></g>"""


GLASSES = ln("M-31-82a12 12 0 1 0 24 0a12 12 0 1 0-24 0M9-82a12 12 0 1 0 24 0a12 12 0 1 0-24 0M-7-82q8-5 16 0", w=4)


def plant(x, y, s=1, pot=P):
    return f'<g transform="translate({x} {y}) scale({s})"><g class="sway"><path d="M0 0C-4-40 2-66 8-92" fill="none" stroke="#23966F" stroke-width="6"/><path d="M4-60c-20-2-32-16-32-34 20 0 32 14 32 34zM6-76c2-24 16-36 36-36 0 22-14 34-36 36zM0-26c-18 2-32-10-34-26 18-2 32 8 34 26zM2-36c18 0 30-10 32-26-18-2-30 8-32 26z" fill="#35B083"/></g><path d="M-20-6h40l-6 46h-28z" fill="{pot}"/></g>'


def cloud(x, y, s=1, c=W, cls="drift"):
    return f'<g transform="translate({x} {y}) scale({s})"><path class="{cls}" d="M20 40a20 20 0 0 1 0-40 30 30 0 0 1 56-8 24 24 0 0 1 34 48z" fill="{c}"/></g>'


def worry():
    return char(150, 236, SKY, "up", "wavy", arms=ln("M-60-52q-18 16-6 30M60-60q24-6 20-34")) + f'<g class="bob b2">{ln("M206 74c-18-30 34-44 34-14s-54 30-42-6 62-26 52 8-46 26-36 4 22-14 20 4", w=6)}</g><circle cx="196" cy="112" r="5" fill="{P}"/><circle cx="188" cy="130" r="3.500" fill="{P}"/>'


def together():
    heart = '<path class="bob b2" d="M150 62c-9-20-38-14-33 9 3 14 20 24 33 35 13-11 30-21 33-35 5-23-24-29-33-9z" fill="#E4553A"/>'
    return heart + char(82, 240, CORAL, "side", "smile", .92, ln("M60-48q20 14 36 6")) + char(220, 240, Y, "left", "smile", .92, ln("M-60-48q-20 14-36 6"), cls="bob b2")


def hard():
    rain = "".join(ln(f"M{x} {y}v12", "#7A62BF", 5) for x, y in [(32, 120), (272, 128), (50, 176), (288, 186), (26, 222), (262, 232)])
    return rain + char(150, 246, LILAC, "calm", "small", .9, ln("M-60-50q-14 18-2 30M60-52q20-8 18-38")) + f'<g class="sway">{ln("M221 172V70")}<path d="M40 92C50 30 110 4 158 8c62 4 112 36 118 84-20-14-36-14-58 0-22-14-40-14-60 0-20-14-38-14-60 0-20-14-38-14-58 0z" fill="{P}"/><path d="M98 92C100 50 130 16 158 8c-60-4-112 26-118 84 20-14 38-14 58 0zM158 8c30 14 56 46 60 84 22-14 38-14 58 0C268 42 220 10 158 8z" fill="#1F5FD6"/></g>'


def mind():
    t = ln("M214 96c-34-34 30-62 38-22s-60 40-46-6 78-14 56 20-62 20-44-16 46 6 20 24c-14 10-24 26-22 54", "#E4553A", 6)
    return char(130, 236, MINT, "side", "small", 1, ln("M-60-52q-20 8-16 28M60-52q20 0 28-20")) + f'<g class="bob b2">{t}</g>' + ln("M216 150q4 60 64 58", "#E4553A", 6)


def life():
    sign = ln("M232 262V70", w=9) + f'<path d="M196 78h66l18 17-18 17h-66z" fill="#E4553A"/><path d="M268 124h-62l-18 17 18 17h62z" fill="#1F5FD6"/>'
    pack = f'<path d="M-76-96h22v76h-22a10 10 0 0 1-10-10v-56a10 10 0 0 1 10-10z" fill="#E4553A"/>'
    return sign + char(118, 236, Y, "up", "smile", 1, ln("M-60-52q-12 18 2 30M60-56q26 0 34-28") + ln("M-36-120v40", "#E4553A", 7), back=pack)


def body():
    can = '<g transform="translate(196 96) rotate(16)"><path d="M0 0h44v40H0z" fill="#1F5FD6"/><path d="M44 12l30-16 6 10-36 24z" fill="#1F5FD6"/>' + ln("M4 2q18-26 36 0", "#1F5FD6", 6) + "</g>"
    drops = "".join(ln(f"M{x} {y}v9", "#3E97CB", 5) for x, y in [(272, 116), (264, 134), (280, 140)])
    return plant(262, 232, .74) + char(120, 236, PINK, "side", "smile", 1, ln("M-60-50q-16 16-4 30M60-56q24-6 30-50")) + can + drops


def online():
    lap = f'<path d="M108 74h176a12 12 0 0 1 12 12v130H96V86a12 12 0 0 1 12-12z" fill="{P}"/><path d="M110 88h172v114H110z" fill="#CFE8F7"/><path d="M78 216h236v10a16 16 0 0 1-16 16H94a16 16 0 0 1-16-16z" fill="#6547BF"/>'
    return lap + char(196, 202, SKY, "open", "smile", .68, legs=False, face=GLASSES, cls="") + char(56, 240, CORAL, "side", "smile", .62, ln("M60-60q22-4 26-32")) + f'<path class="bob b2" d="M60 52c-6-13-25-9-22 6 2 9 13 16 22 23 9-7 20-14 22-23 3-15-16-19-22-6z" fill="#E4553A"/>'


SCENES = dict(online=online, worry=worry, together=together, hard=hard, mind=mind, life=life, body=body)


def chair(c1, c2, c3, who, flip=False, legs=""):
    t = ' transform="matrix(-1 0 0 1 0 0)"' if flip else ""
    return f"""<g{t}>{ln("M-50 100v22M44 100v22", w=8)}<path d="M-72-70a34 34 0 0 1 34-34h24a34 34 0 0 1 34 34V40h-92z" fill="{c1}"/></g>{who}
<g{t}><path d="M-88 6a22 22 0 0 1 44 0v44h98V22a20 20 0 0 1 38 0v62a20 20 0 0 1-20 20H-68a20 20 0 0 1-20-20z" fill="{c3}"/><path d="M-44 28h98v22h-98z" fill="{c2}"/></g>{legs}"""


def hero(talking=True):
    legs = ln("M-16 42q2 24 0 44h-10M16 42q2 24 0 44h10")
    l = chair("#3E7BE0", "#6FA0F0", "#2C5FBD", char(-4, 44, CORAL, "side", "small", .92, ln("M60-50q24 2 30-22"), legs=False), legs=legs)
    r = chair("#7A5BD6", "#A98BEF", "#6547BF", char(4, 44, SKY, "open", "smile", .92, f'<path d="M-96-62l34-12 14 40-34 12z" fill="{W}" stroke="{P}" stroke-width="4"/>' + ln("M-62-34q-10 2-16-4M-84-52l16-6M-80-42l16-6", w=4), legs=False, face=GLASSES, cls="bob b2"), flip=True, legs=legs)
    win = f'<rect x="246" y="52" width="168" height="150" rx="12" fill="{W}"/><path d="M256 62h148v130H256z" fill="#BFE3F6"/><circle cx="366" cy="96" r="18" fill="#FFAE8F"/><path d="M256 156c36-34 66-18 90-4s40 6 58-12v52H256z" fill="{MINT}"/>' + ln("M330 62v130M256 127h148", W, 7)
    lamp = ln("M612 440V150", w=7) + f'<path d="M584 452h56" stroke="{P}" stroke-width="10" stroke-linecap="round"/><path d="M578 160l16-62h36l16 62z" fill="{CORAL}"/>'
    cat = f'<g><path d="M268 462c0-34 106-36 110 0 0 18-110 18-110 0z" fill="{P}"/><path d="M372 462c26 4 30-20 16-26" fill="none" stroke="{P}" stroke-width="10" stroke-linecap="round"/><path d="M252 456c-4-16 0-26 2-36l13 9h15l13-9c4 14 6 24 0 36-8 12-34 12-43 0z" fill="{P}"/>' + ln("M262 446q4 4 8 0M278 446q4 4 8 0", W, 3) + "</g>"
    table = f'<ellipse cx="330" cy="352" rx="42" ry="8" fill="{P}"/>' + ln("M330 352v64M306 420h48", w=7) + f'<path d="M314 322h28v18a8 8 0 0 1-8 8h-12a8 8 0 0 1-8-8z" fill="{W}"/>' + ln("M322 312q-5-7 0-13M334 312q-5-7 0-13", W, 4)
    b1 = f'<g class="talk"><path d="M92 86h118a22 22 0 0 1 22 22v34a22 22 0 0 1-22 22h-52l-26 26v-26H92a22 22 0 0 1-22-22v-34a22 22 0 0 1 22-22z" fill="{W}"/><g fill="{P}"><circle cx="118" cy="125" r="8"/><circle cx="150" cy="125" r="8"/><circle cx="182" cy="125" r="8"/></g></g>'
    b2 = f'<g class="talk t2"><path d="M442 86h100a22 22 0 0 1 22 22v34a22 22 0 0 1-22 22h-32v26l-26-26h-42a22 22 0 0 1-22-22v-34a22 22 0 0 1 22-22z" fill="{P}"/><path d="M492 118c-6-13-25-9-22 6 2 9 13 16 22 23 9-7 20-14 22-23 3-15-16-19-22-6z" fill="{CORAL}"/></g>'
    return f"""<path d="M20 452V300C20 130 150 14 330 14s310 116 310 286v152z" fill="#E6F3FF"/>{win}<path d="M0 452h660" stroke="{P}" stroke-width="7" stroke-linecap="round"/><ellipse cx="330" cy="470" rx="290" ry="26" fill="{CORAL}"/><ellipse cx="330" cy="468" rx="240" ry="18" fill="#FFB5A1"/>{lamp}{plant(40, 412, 1.100, "#7A5BD6")}
<g transform="translate(170 328)">{l}</g><g transform="translate(490 328)">{r}</g>{table}{cat}{b1 + b2 if talking else ""}"""


def skyline():
    def h(x, w, t, c, roof=None, win=W):
        r = f'<path d="M{x-8} {t}l{w/2+8}-34 {w/2+8} 34z" fill="{roof}"/>' if roof else ""
        ws = "".join(f'<rect x="{x+12+i*24}" y="{y}" width="12" height="16" rx="2"/>' for i in range(int((w - 12) // 24)) for y in range(t + 16, 262, 34))
        return r + f'<path d="M{x} {t}h{w}V300H{x}z" fill="{c}"/><g fill="{win}">{ws}</g>'
    tree = lambda x, s=1: f'<g transform="translate({x} 300) scale({s})"><path d="M0 0v-30" stroke="{P}" stroke-width="7"/><path d="M0-112l34 52h-16l24 36h-84l24-36h-16z" fill="#23966F"/></g>'
    tower = f'<path d="M716 300l10-190h8l10 190z" fill="{P}"/><path d="M708 110h44l-8 20h-28z" fill="{CORAL}"/><path d="M730 110V46" stroke="{P}" stroke-width="5"/>'
    boat = f'<g class="bob" transform="translate(0 0)"><path d="M300 352h92l-16 24h-60z" fill="{CORAL}"/><path d="M344 346v-58l40 52z" fill="{W}"/>{ln("M344 350v-64", w=5)}</g>'
    a = h(60, 96, 210, CORAL, "#E4553A") + h(176, 72, 130, LILAC) + h(262, 84, 226, W, "#1F5FD6", SKY) + h(366, 84, 170, MINT) + h(470, 110, 214, Y, "#E4553A") + h(600, 84, 120, "#5FAEDC") + tower + h(776, 84, 156, PINK) + h(880, 100, 222, LILAC, "#6547BF") + h(1000, 72, 142, Y) + h(1092, 96, 206, W, CORAL, LILAC) + h(1210, 84, 166, "#5FAEDC") + h(1314, 90, 226, MINT, "#1F5FD6")
    people = char(455, 290, CORAL, "side", "smile", .36) + char(870, 290, Y, "left", "smile", .36, cls="bob b2") + char(1196, 290, LILAC, "open", "smile", .36)
    return cloud(180, 50, .9) + cloud(900, 40, 1.1) + cloud(1230, 76, .7) + f'<circle cx="520" cy="70" r="36" fill="#FFAE8F"/>' + a + "".join(tree(x, s) for x, s in [(30, .9), (354, .6), (592, .8), (872, .6), (1084, .8), (1420, 1)]) + people + f'<path d="M0 298h1440v142H0z" fill="#2F8FC4"/><path d="M0 298h1440v12H0z" fill="#23966F"/>' + boat + "".join(ln(f"M{x} {y}h{w}", "#7CC4EE", 6) for x, y, w in [(70, 346, 90), (470, 372, 120), (640, 340, 80), (820, 390, 130), (1000, 346, 90), (1180, 380, 110), (180, 400, 120), (1330, 348, 70)])


def write(out):
    d = os.path.join(out, "assets", "img")
    os.makedirs(d, exist_ok=True)
    files = {k: svg(310, 280, f()) for k, f in SCENES.items()}
    files["hero"] = svg(660, 500, hero())
    files["skyline"] = svg(1440, 440, skyline())
    files["lost"] = svg(310, 280, char(150, 236, CORAL, "up", "small", 1, ln("M-60-52q-26-4-28-32M60-52q26-4 28-32")) + f'<text x="226" y="96" font-family="Trebuchet MS,sans-serif" font-weight="700" font-size="74" fill="{P}">?</text>')
    for i, (c, ey) in enumerate([(CORAL, "open"), (SKY, "open"), (LILAC, "open"), (MINT, "open"), (Y, "open"), (PINK, "open")]):
        files[f"sample-{i}"] = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 184 184"><rect width="184" height="184" fill="{list(TINT.values())[(i+2)%6]}"/>{char(92, 186, c, ey, "smile", 1.02, legs=False, face=GLASSES if i % 2 else "", cls="")}</svg>'
    # still version of the scene for the videos
    still = svg(660, 500, '<rect width="660" height="500" fill="#A9D4FA"/>' + hero(False)).replace(STYLE, "")
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "video", "scene.svg"), "w").write(still)
    for k, v in files.items():
        open(os.path.join(d, k + ".svg"), "w").write(v)


if __name__ == "__main__":
    import sys
    write(sys.argv[1])
