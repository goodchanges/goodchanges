"""Draw the six project scenes on the profile.

These don't depend on live data, so run this by hand after changing a scene:
    python scripts/scenes.py
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "art"
W, H = 480, 220

# Outlines of the Kannada syllables "raa" and "ja", 100 units to the em.
RAA = ("M39.4 58.5L35 58.9 31.1 60 27.6 61.7 24.5 64 22.1 66.9 20.2 70.2 19 74.1 18.7 78.3 19 82.6 20.2 86.5 22.1 90 "
       "24.5 92.9 27.6 95.4 31.1 97.2 35 98.3 39.4 98.7 43.6 98.3 47.6 97.2 51.2 95.4 54.2 92.9 56.6 90 58.5 86.5 59.7 82.6 "
       "60.1 78.3 59.7 74.1 58.5 70.2 56.6 66.9 54.2 64 51.2 61.7 47.6 60 43.6 58.9zM5.9 47.2L100.2 47.2 108.4 48 116.3 50.7 "
       "123.4 55.2 129.1 61.6 132.9 69.8 134 74.7 134.3 80.1 133.8 86.1 132.1 91.7 129.5 96.8 126.1 101.2 121.9 104.9 116.9 107.7 "
       "111.4 109.5 105.5 110.1 100.1 109.6 95.3 108.2 91.1 106.1 87.6 103.3 84.8 100 82.7 96.1 81.5 92 81.1 87.6 81.4 83.8 "
       "82.5 80.2 84.2 76.8 86.4 73.8 89.2 71.4 92.5 69.4 96.2 68.2 100.2 67.8 103.2 68.1 105.9 68.9 110.3 71.8 113 75.8 113.9 80.3 "
       "112.9 85 110.6 88.1 107.7 89.8 104.9 90.3 101.9 89.8 99.3 88.3 97.4 85.9 96.7 82.6 97.3 79.6 99.4 76.7 99.3 76.5 97.2 77.3 "
       "94.8 79.2 92.9 82.1 92.1 85.8 93.1 90.6 95.8 94.3 99.9 96.8 105.2 97.7 108.3 97.4 111.3 96.5 116.5 92.9 120.2 87.4 121.2 83.9 "
       "121.5 80 121.2 75.9 120.2 71.9 118.5 68.2 116.1 65 113.1 62.3 109.5 60.2 105.2 58.8 100.3 58.3 64.9 58.3 68 61.9 71.6 69.6 "
       "72.5 73.9 72.9 78.4 72.5 83.1 71.6 87.5 68 95.3 62.6 101.5 55.8 106.2 47.9 109.1 39.4 110.1 30.8 109.1 22.9 106.2 16.1 101.5 "
       "10.7 95.3 7.1 87.5 6.2 83.1 5.9 78.4 6.2 73.9 7.1 69.6 10.7 61.9 13.8 58.3 5.9 58.3z")
JA = ("M25.5 47.2L29.7 47.5 33.3 48.6 36.4 50.3 38.8 52.4 39.6 53.7 39.9 53.7 44.8 59.2 50.1 63.5 55.8 66.2 62.2 67.1 66.5 66.2 "
      "70.1 63.5 72.9 59.2 75 53.6 86.6 58.1 85.2 62.6 83.3 66.7 80.8 70.4 77.9 73.4 74.6 75.9 71 77.8 67.1 78.9 62.9 79.3 56.3 78.4 "
      "50.3 76.2 45 73.1 41.4 70.2 39.2 74.5 35.5 79.1 31.9 83.2 29.2 87.1 28.4 89 28.1 91.1 28.6 93.5 30.2 95.3 32.8 96.4 35.9 96.8 "
      "38.2 96.5 40.5 95.7 44.6 92.7 48.1 88.2 50.8 82.8 57 82.8 59.7 88.2 63.3 92.7 67.6 95.7 70 96.5 72.4 96.8 75.9 96.3 78.6 94.7 "
      "80.4 92.1 81.1 88.7 80.6 85.4 78.9 81.9 88.8 74.3 91.1 77.9 92.7 81.5 93.6 85.3 93.9 89.5 93.5 94.2 92.2 98.3 90.1 101.8 87.6 104.8 "
      "84.5 107.1 81 108.7 77.2 109.7 73.3 110.1 69.4 109.7 65.9 108.7 60.4 105.3 56.6 101 54.1 96.9 53.8 96.9 51.2 101 47 105.3 "
      "41.2 108.7 37.7 109.7 33.6 110.1 27.2 109.2 22.4 106.9 19 103.7 16.8 99.9 15.6 96 15.3 92.4 15.6 88.9 16.4 85.7 19.1 80.2 "
      "22.8 75.6 26.4 71.6 29.1 67.8 29.9 65.9 30.2 63.9 29.8 61.7 28.7 60 26.9 58.7 24.6 58.3 21.8 58.8 19.8 60.3 18.6 62.6 18.2 65.7 "
      "18.3 67.6 18.5 69.5 6.4 71.3 6 68.9 5.9 66.4 6.2 62.6 7.1 59.1 8.6 55.8 10.7 52.9 13.4 50.6 16.8 48.7 20.8 47.6z")


def nightjar():
    bulbs = []
    for i in range(12):
        x = 212 + i * 21.5
        y = 82 + 26 * (1 - ((x - 240) / 240) ** 2)
        state = "never" if i in (4, 9) else "fixed"
        bulbs.append(
            f'<path d="M{x:.1f} {y - 4:.1f}v16" stroke="#0f1130" stroke-width="2"/>'
            f'<circle cx="{x:.1f}" cy="{y + 19:.1f}" r="7.5" fill="#7fd6a0"/>'
            f'<circle class="{state}" style="animation-delay:-{(i * 7 % 5) * .13:.2f}s" cx="{x:.1f}" cy="{y + 19:.1f}" r="7.5" fill="#ff7468"/>')
    style = (".fixed{animation:fix 11s steps(1) infinite}.never{animation:flaky 1.8s steps(1) infinite}"
             "@keyframes flaky{0%{opacity:1}50%{opacity:0}}"
             "@keyframes fix{0%{opacity:1}7%{opacity:0}15%{opacity:1}22%{opacity:0}30%{opacity:1}38%,100%{opacity:0}}"
             ".lid{animation:blink 5.5s infinite;transform-box:fill-box;transform-origin:50% 0}"
             "@keyframes blink{0%,92%,100%{transform:scaleY(0)}95%,97%{transform:scaleY(1)}}"
             "@media(prefers-reduced-motion:reduce){.fixed{opacity:0}.lid{transform:scaleY(0)}}")
    bars = "".join(f"M{x} {y}l9 3" for x, y in ((92, 88), (106, 84), (120, 90), (84, 98), (100, 99), (72, 104), (116, 101), (60, 110)))
    art = f"""
<circle cx="418" cy="44" r="20" fill="#fff0cc"/>
<path d="M30 40h.01M96 26h.01M208 34h.01M296 22h.01M356 60h.01M250 58h.01M160 54h.01" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".6"/>
<path d="M0 176L44 158V184H84V150H136V176H190V160H246V184H300V148H352V172H404V156H446V180H480V220H0z" fill="#1a1c49"/>
<path d="M56 194h8v8h-8zM102 164h8v8h-8zM318 162h8v8h-8zM336 184h8v8h-8zM214 176h8v8h-8zM424 172h8v8h-8z" fill="#ffc861"/>
<path d="M0 82Q240 134 480 82" fill="none" stroke="#0f1130" stroke-width="3"/>
{''.join(bulbs)}
<path d="M28 116L84 82Q108 64 134 62Q170 58 174 84Q174 108 138 113Q92 120 28 116z" fill="#a87b5c"/>
<path d="M28 116L84 84Q112 76 128 92Q128 108 92 113Q60 118 28 116z" fill="#7d5744"/>
<path d="{bars}" stroke="#d3a988" stroke-width="3" stroke-linecap="round"/>
<path d="M172 80l14 5-15 6z" fill="#2c2032"/>
<path d="M140 100q14 6 28-4" stroke="#f1dcc4" stroke-width="5" fill="none" stroke-linecap="round"/>
<circle cx="154" cy="80" r="10" fill="#ffd98a"/><circle cx="156" cy="80" r="7" fill="#1a1430"/><circle cx="159" cy="77" r="2.2" fill="#fff"/>
<rect class="lid" x="143" y="69" width="22" height="22" rx="10" fill="#a87b5c"/>
<path d="M118 112v9M128 111v9" stroke="#2c2032" stroke-width="3" stroke-linecap="round"/>"""
    return "#2a2e6d", style, art


def lightproof():
    heights = (52, 58, 34, 55, 24, 48, 40)
    columns = "".join(
        f'<rect x="{206 + i * 14}" y="{142 - h}" width="9" height="{h}" rx="2" fill="{"#ffc861" if h >= 46 else "#ff7468"}"/>'
        for i, h in enumerate(heights))
    style = (".off{animation:cut 9s steps(1) infinite}.lit{animation:lit 9s steps(1) infinite}"
             "@keyframes cut{0%{opacity:0}45%{opacity:1}48%{opacity:0}50%{opacity:1}82%,100%{opacity:0}}"
             "@keyframes lit{0%{opacity:1}45%{opacity:0}48%{opacity:1}50%{opacity:0}82%,100%{opacity:1}}"
             "@media(prefers-reduced-motion:reduce){.off{opacity:0}}")
    art = f"""
<rect y="176" width="480" height="44" fill="#9c6524"/>
<path d="M388 0v44" stroke="#3b2a3a" stroke-width="3"/>
<g class="lit"><circle cx="388" cy="70" r="62" fill="#fff1c4" opacity=".35"/><circle cx="388" cy="70" r="40" fill="#fff1c4" opacity=".5"/></g>
<path d="M378 44h20v12h-20z" fill="#3b2a3a"/><circle cx="388" cy="72" r="18" fill="#6a5a68"/><circle class="lit" cx="388" cy="72" r="18" fill="#fff6dc"/>
<rect class="off" width="480" height="220" fill="#17193f" opacity=".6"/>
<rect x="44" y="66" width="76" height="62" rx="8" fill="#f6ead4"/>
<circle cx="64" cy="88" r="4" fill="#3b2a3a"/><circle cx="64" cy="106" r="4" fill="#3b2a3a"/><rect x="92" y="82" width="16" height="30" rx="3" fill="#d9c6a4"/>
<rect class="lit" x="94" y="84" width="12" height="13" rx="2" fill="#d9483b"/>
<path d="M66 97C70 178 150 190 184 172" fill="none" stroke="#2c2032" stroke-width="5" stroke-linecap="round"/>
<rect x="56" y="82" width="20" height="30" rx="6" fill="#2c2032"/>
<rect x="184" y="24" width="140" height="174" rx="18" fill="#20223f"/><rect x="193" y="35" width="122" height="152" rx="9" fill="#33376b"/>
<path d="M200 96H308" stroke="#dcf0ff" stroke-width="2" stroke-dasharray="4 5"/>{columns}
<path d="M204 160h70M204 172h44" stroke="#8f95cf" stroke-width="5" stroke-linecap="round"/>
<circle cx="296" cy="54" r="11" fill="#5a5f9c"/><circle class="lit" cx="296" cy="54" r="11" fill="#7fd6a0"/><path d="M298 46l-7 10h5l-2 7 7-10h-5z" fill="#20223f"/>
<path d="M204 54h52" stroke="#dcf0ff" stroke-width="6" stroke-linecap="round"/>"""
    return "#d3933a", style, art


def maatra():
    style = (".ra1{animation:goa 10s infinite}.ra2{animation:coa 10s infinite}.ja1{animation:gob 10s infinite}.ja2{animation:cob 10s infinite}"
             "@keyframes goa{0%,18%{opacity:1}23%,94%{opacity:0}100%{opacity:1}}@keyframes coa{0%,18%{opacity:0}23%,94%{opacity:1}100%{opacity:0}}"
             "@keyframes gob{0%,42%{opacity:1}47%,94%{opacity:0}100%{opacity:1}}@keyframes cob{0%,42%{opacity:0}47%,94%{opacity:1}100%{opacity:0}}"
             "@media(prefers-reduced-motion:reduce){.ra1,.ja2{opacity:0}.ra2,.ja1{opacity:1}.ja2{opacity:0}}")
    lines = "".join(f"M{x} {y}h{w}" for x, y, w in (
        (84, 158, 58), (152, 158, 66), (84, 174, 96), (190, 174, 26), (262, 158, 40), (312, 158, 82), (262, 174, 74), (346, 174, 34),
        (84, 48, 40), (134, 48, 82), (262, 48, 92), (364, 48, 30)))
    letters = 'fill="none" stroke="#3a1f4d" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"'
    art = f"""
<path d="M46 36Q144 10 240 34Q336 10 434 36V204Q336 180 240 204Q144 180 46 204z" fill="#5f1f40"/>
<path d="M56 28Q148 4 240 28V194Q148 170 56 194z" fill="#fff8ea"/><path d="M424 28Q332 4 240 28V194Q332 170 424 194z" fill="#fbeed6"/>
<path d="M240 28V194" stroke="#e2cba6" stroke-width="3"/>
<path d="{lines}" stroke="#dcc7a8" stroke-width="6" stroke-linecap="round"/>
<g class="ra1" {letters}><path transform="translate(98 130)" d="M0 0V-50M0-30A20 20 0 0 1 20-50H24"/><path transform="translate(142 130)" d="M42-25A21 25 0 1 1 0-25A21 25 0 1 1 42-25M42-50V0"/></g>
<g class="ja1" {letters}><path transform="translate(282 130)" d="M12-50V6A17 17 0 0 1-5 22H-9M12-68v.01"/><path transform="translate(318 130)" d="M42-25A21 25 0 1 1 0-25A21 25 0 1 1 42-25M42-50V0"/></g>
<path class="ra2" transform="translate(84 20)" d="{RAA}" fill="#c22f63"/>
<path class="ja2" transform="translate(278 20)" d="{JA}" fill="#c22f63"/>"""
    return "#cc6289", style, art


def rajai():
    patches, colors = [], ("#d9566f", "#efa948", "#3f9aa3", "#8d7ad0", "#e58a5a", "#6fae72")
    for row in range(3):
        for col in range(9):
            patches.append(f'<rect x="{130 + col * 36}" y="{98 + row * 32}" width="36" height="32" fill="{colors[(col * 2 + row * 3) % 6]}"/>'
                           f'<path d="M{148 + col * 36} {106 + row * 32}l6 8-6 8-6-8z" fill="#fff" opacity=".45"/>')
    style = (".phone{animation:ring 9s infinite;transform-box:fill-box;transform-origin:50% 100%}"
             "@keyframes ring{0%,40%,62%,100%{transform:none}42%,46%,50%,54%,58%{transform:rotate(-7deg)}44%,48%,52%,56%,60%{transform:rotate(7deg)}}"
             ".wave{animation:wave 9s infinite}@keyframes wave{0%,40%,63%,100%{opacity:0}43%,60%{opacity:1}}"
             ".asleep{animation:asleep 9s steps(1) infinite}.awake{animation:awake 9s steps(1) infinite}"
             "@keyframes asleep{0%{opacity:1}47%{opacity:0}80%,100%{opacity:1}}@keyframes awake{0%{opacity:0}47%{opacity:1}80%,100%{opacity:0}}"
             ".breath{animation:breath 4.5s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:50% 100%}@keyframes breath{to{transform:scaleY(1.035)}}"
             "@media(prefers-reduced-motion:reduce){.awake,.wave{opacity:0}}")
    art = f"""
<rect x="286" y="18" width="104" height="70" rx="6" fill="#dbe6f7"/><path d="M286 66q26-18 52-4t52-8v28a6 6 0 0 1-6 6h-92a6 6 0 0 1-6-6z" fill="#b9c9e8"/><path d="M338 18v70M286 52h104" stroke="#f5f8ff" stroke-width="6"/>
<rect y="186" width="480" height="34" fill="#34437a"/>
<path d="M30 78h14v124H30zM446 122h14v80h-14z" fill="#7a4a35"/><rect x="36" y="160" width="418" height="30" rx="5" fill="#93593f"/>
<rect x="48" y="118" width="116" height="46" rx="20" fill="#fdf6ec"/>
<circle cx="112" cy="104" r="31" fill="#c98d64"/>
<path d="M80 104a32 32 0 0 1 60-17q-16 8-30 3q-10 12-30 14z" fill="#2a1c26"/>
<g class="asleep"><path d="M100 110q6 5 12 0M122 110q5 5 10 0" stroke="#2a1c26" stroke-width="3" fill="none" stroke-linecap="round"/>
<path d="M156 62h14l-14 16h14M182 34h18l-18 20h18" stroke="#eaf0ff" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>
<g class="awake"><circle cx="106" cy="109" r="6.5" fill="#fff"/><circle cx="127" cy="109" r="6.5" fill="#fff"/><circle cx="108" cy="109" r="3.2" fill="#2a1c26"/><circle cx="129" cy="109" r="3.2" fill="#2a1c26"/></g>
<clipPath id="q"><path d="M136 178Q122 132 150 118Q214 78 300 98Q392 92 440 134Q454 156 448 182z"/></clipPath>
<g class="breath"><g clip-path="url(#q)">{''.join(patches)}</g><path d="M136 178Q122 132 150 118" stroke="#fff4e0" stroke-width="11" fill="none" stroke-linecap="round"/></g>
<g class="phone"><rect x="404" y="58" width="38" height="66" rx="7" fill="#1d2040"/><rect x="409" y="65" width="28" height="50" rx="3" fill="#ffc861"/><path d="M417 82q-1 14 13 17l3-5-6-4-3 2q-3-2-3-5l3-2-2-6z" fill="#1d2040"/></g>
<path class="wave" d="M396 70q-8 16 0 34M386 62q-12 24 0 50M450 70q8 16 0 34M460 62q12 24 0 50" stroke="#ffc861" stroke-width="4" fill="none" stroke-linecap="round"/>"""
    return "#5568a8", style, art


def wedding():
    garland = []
    for swag in range(4):
        for step in range(13):
            t = step / 12
            x, y = swag * 120 + t * 120, 6 + 4 * 30 * t * (1 - t)
            garland.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="{"#ffb02e" if step % 2 else "#ff7f2a"}"/>')

    def relative(x, skin, hair, cloth, bindi, top):
        feature = ('<circle cx="0" cy="-15" r="3" fill="#d1264d"/>' if bindi else
                   '<path d="M-13 15q6-7 13-1q7-6 13 1q-7 5-13 1q-6 4-13-1z" fill="#2a1c26"/>')
        crown = (f'<circle cx="0" cy="-41" r="13" fill="{hair}"/><path d="M-34 0a34 34 0 0 1 68 0q-10-22-34-23q-24 1-34 23z" fill="{hair}"/>' if bindi else
                 f'<path d="M-37-10Q-34-46 0-46Q34-46 37-10Q0-26-37-10z" fill="{hair}"/><path d="M8-44q10-22 22-14q-4 10-14 20z" fill="#ffc861"/>')
        return (f'<g transform="translate({x} {top})"><path d="M-56 96Q-54 32 0 32T56 96z" fill="{cloth}"/>'
                f'<circle r="33" fill="{skin}"/>{crown}{feature}'
                '<ellipse cx="-12" cy="-2" rx="8.5" ry="9.5" fill="#fff"/><ellipse cx="12" cy="-2" rx="8.5" ry="9.5" fill="#fff"/>'
                '<g class="eyes"><circle cx="-12" cy="1" r="4.4" fill="#1d1226"/><circle cx="12" cy="1" r="4.4" fill="#1d1226"/></g>'
                + ('<path d="M-7 17q7-5 14 0" stroke="#7d2a35" stroke-width="3" fill="none" stroke-linecap="round"/>' if bindi else "") + "</g>")

    style = (".you{animation:sneak 9s ease-in-out infinite alternate}@keyframes sneak{from{transform:translateX(-178px)}to{transform:translateX(178px)}}"
             ".eyes{animation:look 9s ease-in-out infinite alternate}@keyframes look{from{transform:translateX(-4px)}to{transform:translateX(4px)}}"
             "@media(prefers-reduced-motion:reduce){.you,.eyes{animation:none}}")
    art = f"""
<path d="M0 0H480V120Q240 60 0 120z" fill="#a33c70"/>
{''.join(garland)}
{relative(92, "#c98d64", "#2a1c26", "#2f9a8f", True, 104)}{relative(240, "#b97a54", "#c22f4c", "#e9dcc0", False, 98)}{relative(388, "#d6a077", "#6b6470", "#e59a2f", True, 104)}
<path d="M0 182H480V220H0z" fill="#4a1a3a"/>
<g class="you"><g transform="translate(240 178)"><path d="M-15 30Q-15 0 0 0T15 30z" fill="#6fc3d8"/><circle cy="-10" r="13" fill="#c98d64"/><path d="M-13-11a13 13 0 0 1 26 0q-12-8-26 0z" fill="#1d1226"/><path d="M-6-7h4M3-7h4" stroke="#1d1226" stroke-width="2.6" stroke-linecap="round"/><path d="M16-20q7 5 5 11q-6 0-7-5z" fill="#cfeaff"/></g></g>"""
    return "#8a2d5e", style, art


def budget():
    def coins(x, y, count):
        return "".join(
            f'<path d="M{x - 18} {y - i * 9}v6a18 6 0 0 0 36 0v-6z" fill="#d18a1f"/><ellipse cx="{x}" cy="{y - i * 9}" rx="18" ry="6" fill="#ffcf5c"/>'
            for i in range(count))

    style = (".c1{animation:drop1 8s infinite}.c2{animation:drop2 8s infinite}"
             "@keyframes drop1{0%,6%{transform:translateY(-90px);opacity:0}10%{opacity:1}20%,92%{transform:none;opacity:1}98%,100%{transform:none;opacity:0}}"
             "@keyframes drop2{0%,38%{transform:translateY(-46px);opacity:0}43%{transform:translateY(-34px);opacity:1}54%,100%{transform:translateY(30px);opacity:1}}"
             "@media(prefers-reduced-motion:reduce){.c1,.c2{animation:none}}")
    art = f"""
<path d="M0 178H480V220H0z" fill="#22584d"/>
<path d="M62 100v82M142 100v82M212 100v82M292 100v82" stroke="#1b3f3b" stroke-width="7"/>
<rect x="36" y="28" width="132" height="84" rx="6" fill="#fff8ea"/><rect x="44" y="36" width="116" height="68" rx="3" fill="#e2668f"/><path d="M90 54v32l28-16z" fill="#fff8ea"/>
<rect x="186" y="28" width="132" height="84" rx="6" fill="#d5dcd4"/><rect x="194" y="36" width="116" height="68" rx="3" fill="#94aaa4"/><path d="M238 56l28 28M266 56l-28 28" stroke="#fff8ea" stroke-width="8" stroke-linecap="round"/>
{coins(102, 192, 4)}<g class="c1">{coins(102, 156, 1)}</g>
<clipPath id="slot"><rect x="350" y="0" width="100" height="93"/></clipPath>
<g clip-path="url(#slot)"><g class="c2"><circle cx="400" cy="72" r="14" fill="#ffcf5c"/><circle cx="400" cy="72" r="9" fill="none" stroke="#d18a1f" stroke-width="3"/></g></g>
<path d="M400 84C450 84 452 124 446 146Q438 192 400 192T354 146C348 124 350 84 400 84z" fill="#c4633f"/>
<path d="M388 84q0-8 12-8t12 8z" fill="#a84f30"/><path d="M382 95h36" stroke="#5e2616" stroke-width="7" stroke-linecap="round"/>
<path d="M355 132q45 14 90 0M360 150q40 12 80 0" stroke="#f3d2a5" stroke-width="4" fill="none"/><path d="M372 141h.01M386 144h.01M400 145h.01M414 144h.01M428 141h.01" stroke="#f3d2a5" stroke-width="6" stroke-linecap="round"/>"""
    return "#3d8a78", style, art


SCENES = {
    "nightjar": (nightjar, "A nightjar on a wire watches twelve test lights. Ten turn green and two keep flickering."),
    "lightproof": (lightproof, "A phone plugged into the wall charts the week's electricity when the bulb goes out."),
    "maatra": (maatra, "An open book where the English letters of the word raja turn into Kannada letters."),
    "rajai-mode": (rajai, "Someone sleeping under a patchwork quilt wakes when their phone rings."),
    "log-kya-kahenge": (wedding, "Three wedding relatives follow a guest with their eyes as the guest sneaks past."),
    "campaign-budget-agent": (budget, "Coins go to one billboard, none to a rejected one, and the rest into a clay money bank."),
}


def main():
    OUT.mkdir(exist_ok=True)
    for name, (scene, title) in SCENES.items():
        background, style, art = scene()
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t"><title id="t">{title}</title>'
               f'<style>{style}@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>'
               f'<clipPath id="card"><rect width="{W}" height="{H}" rx="10"/></clipPath>'
               f'<g clip-path="url(#card)"><rect width="{W}" height="{H}" fill="{background}"/>{art}</g></svg>')
        target = OUT / f"{name}.svg"
        target.write_text(svg, encoding="utf-8", newline="\n")
        print(f"{target.name}: {target.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
