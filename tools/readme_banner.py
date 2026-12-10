"""Build the README banner for steelpl/lecture as a self-contained SVG."""
import sys

W, H = 1280, 520
FONT = ("'Pretendard','Noto Sans KR','Noto Sans CJK KR','Apple SD Gothic Neo',"
        "'Malgun Gothic','Segoe UI',sans-serif")

BG1, BG2 = "#0b2540", "#123b5e"
INK = "#eaf2f8"
MUTED = "#9fb8cc"
WATER = "#4fb3e8"
ACC = {
    "CE100": "#7cc4ff",
    "CE202": "#f2b84b",
    "CE273": "#b59cf5",
    "CE272": "#4fb3e8",
    "CE387": "#5fd3a5",
    "CE776": "#f0846b",
}

out = []
a = out.append

a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
  f'role="img" aria-labelledby="t d">')
a('<title id="t">Lecture: 강의별 주차 실습 자료</title>')
a('<desc id="d">슬라이드로 개념을 익히고 Colab 노트북과 Excel로 데이터를 계산해 결과를 해석하는 흐름, '
  '그리고 학부 1학기, 학부 2학기, 대학원 과목 여섯 개를 보여 주는 그림</desc>')
a('<defs>')
a(f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG1}"/>'
  f'<stop offset="1" stop-color="{BG2}"/></linearGradient>')
a('<marker id="ar" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
  f'<path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/></marker>')
a('</defs>')
a(f'<rect width="{W}" height="{H}" rx="22" fill="url(#bg)"/>')

# subtle wave along the bottom edge
a(f'<path d="M0,{H-46} C160,{H-70} 320,{H-22} 480,{H-46} S800,{H-70} 960,{H-46} S1200,{H-28} {W},{H-50} '
  f'L{W},{H-22} Q{W},{H} {W-22},{H} L22,{H} Q0,{H} 0,{H-22} z" fill="{WATER}" opacity="0.10"/>')

# ---------------- title block ----------------
a(f'<g font-family="{FONT}">')
a(f'<text x="56" y="104" font-size="64" font-weight="800" fill="{INK}" letter-spacing="1">Lecture</text>')
a(f'<text x="58" y="146" font-size="22" font-weight="500" fill="{INK}">주차별 실습 자료</text>')
a(f'<text x="58" y="176" font-size="16" fill="{MUTED}">경희대학교 사회기반시스템공학과 · WreBigDL</text>')
a('</g>')

# ---------------- flow strip: 개념 -> 계산 -> 해석 ----------------
def step_box(x, y, w, h, label, sub, icon):
    a(f'<g transform="translate({x},{y})">')
    a(f'<rect width="{w}" height="{h}" rx="14" fill="#ffffff" fill-opacity="0.07" '
      f'stroke="#ffffff" stroke-opacity="0.18"/>')
    a(f'<g transform="translate(16,{h/2-22})">{icon}</g>')
    a(f'<text x="80" y="{h/2-4}" font-family="{FONT}" font-size="18" font-weight="700" fill="{INK}">{label}</text>')
    a(f'<text x="80" y="{h/2+20}" font-family="{FONT}" font-size="14" fill="{MUTED}">{sub}</text>')
    a('</g>')

ic_slide = (f'<rect x="2" y="4" width="44" height="32" rx="4" fill="none" stroke="{INK}" stroke-width="2.5"/>'
            f'<line x1="24" y1="36" x2="24" y2="44" stroke="{INK}" stroke-width="2.5"/>'
            f'<line x1="14" y1="44" x2="34" y2="44" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
            f'<polyline points="9,28 17,20 24,25 37,12" fill="none" stroke="{WATER}" stroke-width="2.5" '
            f'stroke-linejoin="round" stroke-linecap="round"/>')
ic_calc = (f'<rect x="0" y="2" width="28" height="38" rx="3" fill="none" stroke="{INK}" stroke-width="2.5"/>'
           f'<text x="14" y="27" text-anchor="middle" font-family="Consolas,Menlo,monospace" font-size="13" '
           f'font-weight="700" fill="{WATER}">py</text>'
           f'<rect x="22" y="10" width="28" height="32" rx="3" fill="{BG2}" stroke="{INK}" stroke-width="2.5"/>'
           f'<line x1="22" y1="21" x2="50" y2="21" stroke="{INK}" stroke-width="1.6"/>'
           f'<line x1="22" y1="31" x2="50" y2="31" stroke="{INK}" stroke-width="1.6"/>'
           f'<line x1="34" y1="10" x2="34" y2="42" stroke="{INK}" stroke-width="1.6"/>'
           f'<rect x="35" y="22" width="14" height="8" fill="#5fd3a5" opacity="0.8"/>')
ic_read = (f'<line x1="4" y1="40" x2="46" y2="40" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
           f'<line x1="4" y1="40" x2="4" y2="4" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>'
           + "".join(f'<circle cx="{cx}" cy="{cy}" r="3" fill="{INK}"/>' for cx, cy in
                     [(11, 33), (17, 30), (22, 25), (29, 22), (34, 16), (40, 12)])
           + f'<line x1="8" y1="36" x2="44" y2="9" stroke="#f2b84b" stroke-width="2.5" stroke-linecap="round"/>')

fx, fy, fw, fh, gap = 588, 56, 186, 96, 42
steps = [("개념", "슬라이드·손계산", ic_slide),
         ("계산", "Colab · Excel", ic_calc),
         ("해석", "결과·한계 설명", ic_read)]
for i, (lab, sub, ic) in enumerate(steps):
    x = fx + i * (fw + gap)
    step_box(x, fy, fw, fh, lab, sub, ic)
    if i < 2:
        a(f'<line x1="{x+fw+6}" y1="{fy+fh/2}" x2="{x+fw+gap-6}" y2="{fy+fh/2}" '
          f'stroke="{MUTED}" stroke-width="2.5" marker-end="url(#ar)"/>')

# ---------------- course tiles ----------------
icons = {}
c = ACC["CE100"]
icons["CE100"] = (f'<rect x="0" y="4" width="60" height="44" rx="6" fill="none" stroke="{c}" stroke-width="3"/>'
                  f'<line x1="0" y1="14" x2="60" y2="14" stroke="{c}" stroke-width="2"/>'
                  f'<polyline points="12,24 20,31 12,38" fill="none" stroke="{c}" stroke-width="3" '
                  f'stroke-linecap="round" stroke-linejoin="round"/>'
                  f'<line x1="25" y1="38" x2="40" y2="38" stroke="{c}" stroke-width="3" stroke-linecap="round"/>')
c = ACC["CE202"]
bars = [(4, 40), (13, 30), (22, 16), (31, 10), (40, 18), (49, 32)]
icons["CE202"] = ("".join(f'<rect x="{bx}" y="{by+4}" width="7" height="{44-by}" fill="{c}" opacity="0.35"/>'
                          for bx, by in bars)
                  + f'<path d="M0,46 C14,46 18,12 30,12 S46,46 62,46" fill="none" stroke="{c}" stroke-width="3"/>'
                  f'<line x1="0" y1="48" x2="62" y2="48" stroke="{c}" stroke-width="2"/>')
c = ACC["CE273"]
icons["CE273"] = (f'<path d="M2,8 Q28,64 60,20" fill="none" stroke="{c}" stroke-width="3"/>'
                  f'<line x1="0" y1="40" x2="62" y2="40" stroke="{c}" stroke-width="1.6" opacity="0.6"/>'
                  f'<line x1="54" y1="12" x2="36" y2="44" stroke="{INK}" stroke-width="1.8" stroke-dasharray="3 3"/>'
                  f'<circle cx="54" cy="13" r="3.5" fill="{c}"/><circle cx="38" cy="40" r="3.5" fill="{c}"/>'
                  f'<circle cx="31.5" cy="40" r="3.5" fill="{INK}"/>')
c = ACC["CE272"]
icons["CE272"] = (f'<path d="M0,12 L0,46 L62,46 L62,12" fill="none" stroke="{c}" stroke-width="3" '
                  f'stroke-linejoin="round"/>'
                  f'<path d="M2,24 C14,20 22,28 32,24 S50,20 60,24 L60,44 L2,44 z" fill="{c}" opacity="0.35"/>'
                  f'<path d="M2,24 C14,20 22,28 32,24 S50,20 60,24" fill="none" stroke="{c}" stroke-width="2.5"/>'
                  f'<line x1="12" y1="35" x2="44" y2="35" stroke="{INK}" stroke-width="2.2"/>'
                  f'<polyline points="39,31 45,35 39,39" fill="none" stroke="{INK}" stroke-width="2.2"/>')
c = ACC["CE387"]
dots = [(6, 6), (18, 6), (30, 6), (6, 18), (18, 18), (30, 18), (6, 30), (18, 30), (30, 30)]
op = [0.9, 0.4, 0.7, 0.3, 1.0, 0.5, 0.6, 0.35, 0.85]
icons["CE387"] = ("".join(f'<rect x="{dx-5}" y="{dy+2}" width="10" height="10" rx="2" fill="{c}" opacity="{o}"/>'
                          for (dx, dy), o in zip(dots, op))
                  + f'<line x1="40" y1="25" x2="48" y2="25" stroke="{INK}" stroke-width="2.2"/>'
                  f'<polyline points="45,21 49,25 45,29" fill="none" stroke="{INK}" stroke-width="2.2"/>'
                  f'<circle cx="56" cy="16" r="3" fill="{c}"/><circle cx="56" cy="26" r="3" fill="{c}"/>'
                  f'<circle cx="56" cy="36" r="3" fill="{c}"/>')
c = ACC["CE776"]
icons["CE776"] = (f'<path d="M14,22 a9,9 0 0 1 16,-7 a10,10 0 0 1 18,5 a7,7 0 0 1 -2,14 L16,34 a6,6 0 0 1 -2,-12 z" '
                  f'fill="none" stroke="{c}" stroke-width="2.8" stroke-linejoin="round"/>'
                  f'<path d="M24,40 q-3,5 0,8 q3,-3 0,-8 z" fill="{WATER}"/>'
                  f'<path d="M38,40 q-3,5 0,8 q3,-3 0,-8 z" fill="{WATER}"/>'
                  f'<path d="M4,44 A28,28 0 0 1 4,12" fill="none" stroke="{c}" stroke-width="2.2" '
                  f'opacity="0.7"/><polyline points="1,16 4,11 9,14" fill="none" stroke="{c}" stroke-width="2.2" '
                  f'opacity="0.7"/>')

courses = [
    ("CE100", ["공학프로그래밍입문"]),
    ("CE202", ["공학통계학"]),
    ("CE273", ["수치해석및실습"]),
    ("CE272", ["수리학"]),
    ("CE387", ["수자원빅데이터", "분석및실습"]),
    ("CE776", ["Climate Change and", "Carbon/Water Cycle"]),
]
groups = [("학부 1학기", 0, 3), ("학부 2학기", 3, 5), ("대학원 · English", 5, 6)]

tx0, ty, tw, th, tg = 56, 262, 180, 200, 14
group_gap = 12
xs = []
x = tx0
for i in range(6):
    if i in (3, 5):
        x += group_gap
    xs.append(x)
    x += tw + tg

for name, i0, i1 in groups:
    gx0, gx1 = xs[i0], xs[i1 - 1] + tw
    a(f'<text x="{gx0}" y="{ty-18}" font-family="{FONT}" font-size="15" font-weight="700" '
      f'fill="{MUTED}" letter-spacing="0.5">{name}</text>')
    a(f'<line x1="{gx0}" y1="{ty-10}" x2="{gx1}" y2="{ty-10}" stroke="{MUTED}" stroke-opacity="0.45" '
      f'stroke-width="1.5"/>')

for (code, lines), x in zip(courses, xs):
    col = ACC[code]
    a(f'<g transform="translate({x},{ty})">')
    a(f'<rect width="{tw}" height="{th}" rx="16" fill="#ffffff" fill-opacity="0.06" '
      f'stroke="{col}" stroke-opacity="0.55" stroke-width="1.5"/>')
    a(f'<clipPath id="clip{code}"><rect width="{tw}" height="{th}" rx="16"/></clipPath>')
    a(f'<rect x="0" y="0" width="{tw}" height="6" fill="{col}" opacity="0.9" clip-path="url(#clip{code})"/>')
    a(f'<g transform="translate({tw/2-31},30)">{icons[code]}</g>')
    a(f'<text x="{tw/2}" y="122" text-anchor="middle" font-family="{FONT}" font-size="15" '
      f'font-weight="800" fill="{col}" letter-spacing="1">{code}</text>')
    fs = 14 if code == "CE776" else 17
    for k, ln in enumerate(lines):
        a(f'<text x="{tw/2}" y="{150 + k*22}" text-anchor="middle" font-family="{FONT}" '
          f'font-size="{fs}" font-weight="600" fill="{INK}">{ln}</text>')
    a('</g>')

a('</svg>')
open(sys.argv[1], "w", encoding="utf-8").write("\n".join(out) + "\n")
print("right edge of last tile:", xs[-1] + tw, "of", W)
