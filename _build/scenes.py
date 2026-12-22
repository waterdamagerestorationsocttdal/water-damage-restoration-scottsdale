"""Flat illustrations that hold each photo spot until a real photo replaces it.

A scene is written as "wall floor | item@x item@x*scale^y ..." where x and y are
percentages of the picture. Floor items stand on the floor unless y is given.
"""
import random

NAVY, NAVY2, ORANGE, WATER, STEEL = '#0B1F3A', '#27507F', '#FF7A1F', '#4FA3E3', '#8FA2B6'
FLOORS = {'tile': '#CBB49F', 'wood': '#B98B63', 'concrete': '#B9C2CC', 'carpet': '#A9B7C6', 'desert': '#D9BE98'}


def r(x, y, w, h, f, rx=0, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}"' + (f' rx="{rx}"' if rx else '') + f'{extra}/>'


def c(x, y, rad, f, extra=''):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{f}"{extra}/>'


def p(d, f='none', st='', w=0, extra=''):
    return f'<path d="{d}" fill="{f}"' + (f' stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if st else '') + f'{extra}/>'


# Every item is drawn around (0,0) at its bottom centre, about 100 units tall.
ITEMS = {
    'airmover': r(-46, -14, 92, 14, NAVY, 4) + p('M-44-14q-6-66 40-70 48 0 48 48v22Z', ORANGE) + c(-2, -44, 24, NAVY) + c(-2, -44, 7, STEEL) + p('M-2-68v48M-26-44h48M-19-61l34 34M15-61l-34 34', st=STEEL, w=2.5) + r(30, -34, 26, 20, NAVY, 3),
    'dehu': r(-36, -112, 72, 104, NAVY2, 8) + r(-26, -100, 52, 34, NAVY, 4) + p('M-20-92h40M-20-83h40M-20-74h40', st=STEEL, w=3) + r(-22, -54, 24, 14, ORANGE, 3) + c(16, -47, 6, WATER) + c(-24, -6, 8, NAVY) + c(24, -6, 8, NAVY) + p('M36-24q30 0 34 22', st=WATER, w=5),
    'scrubber': r(-44, -86, 88, 80, '#fff', 6, f' stroke="{STEEL}" stroke-width="3"') + c(0, -46, 26, NAVY2) + c(0, -46, 9, STEEL) + p('M0-72v52M-26-46h52', st=STEEL, w=3) + r(-44, -86, 88, 12, ORANGE, 4) + c(-30, -5, 7, NAVY) + c(30, -5, 7, NAVY),
    'duct': p('M0-6C40-6 34-150 90-150S120-240 150-250', st='#F3E9D2', w=30) + p('M0-6C40-6 34-150 90-150S120-240 150-250', st='#D8C79F', w=30, extra=' stroke-dasharray="3 13"'),
    'extractor': r(-34, -74, 68, 60, NAVY2, 10) + r(-24, -96, 48, 24, ORANGE, 6) + c(-22, -8, 10, NAVY) + c(22, -8, 10, NAVY) + p('M30-60C90-90 100-150 128-120L176-8', st=NAVY, w=7) + p('M150-6h56l-8-16h-40Z', ORANGE),
    'pump': r(-36, -50, 72, 40, NAVY2, 8) + r(-22, -72, 44, 24, ORANGE, 5) + c(-36, -30, 13, NAVY) + r(-42, -10, 84, 10, NAVY, 3) + p('M34-34C90-40 80-4 150-6', st=NAVY, w=12),
    'meter': '<g transform="rotate(9 0 -70)">' + r(-40, -146, 80, 146, NAVY, 13) + r(-29, -133, 58, 48, ORANGE, 4) + p('M-21-96l11-14 10 7 20-21', st=NAVY, w=5) + c(0, -50, 14, NAVY2) + r(-20, -166, 6, 22, STEEL) + r(14, -166, 6, 22, STEEL) + '</g>',
    'camera': '<g transform="rotate(-7 0 -80)">' + r(-62, -150, 124, 92, NAVY, 10) + r(-50, -140, 100, 72, '#3B2A6B', 3) + p('M-50-68v-34q22-30 44-14t30-6 26 12v42Z', '#C2447A') + p('M-22-68q6-32 24-24t20 24Z', ORANGE) + p('M-16-58h32v56q-16 8-32 0Z', NAVY2) + r(-10, -46, 20, 10, ORANGE, 3) + '</g>',
    'sofa': p('M-88-60q0-14 14-14h14v36H60v-36h14q14 0 14 14v52H-88Z', NAVY2) + p('M-58-104H58q10 0 10 10v52H-68v-52q0-10 10-10Z', NAVY2) + r(-78, -10, 12, 12, NAVY) + r(66, -10, 12, 12, NAVY) + r(18, -78, 40, 34, ORANGE, 6),
    'plant': p('M-20-46h40l-6 46h-28Z', '#D9A583') + p('M0-48v-86M0-80h-18v-26M0-94h18v-26', st='#3F7A5C', w=11),
    'cabinets': r(-120, -92, 240, 88, '#F7F9FC', 3, f' stroke="{STEEL}" stroke-width="3"') + r(-126, -104, 252, 13, NAVY, 2) + p('M-40-90v84M40-90v84', st=STEEL, w=3) + c(-52, -50, 4, ORANGE) + c(-28, -50, 4, ORANGE) + c(52, -50, 4, ORANGE) + p('M0-104v-34q0-16 18-16t18 16v6', st=STEEL, w=8) + r(-120, -4, 240, 4, NAVY),
    'opencabinet': r(-90, -92, 180, 88, '#3A4C63', 3) + r(-96, -104, 192, 13, NAVY, 2) + p('M0-90v26q0 14 16 14h34v-30', st=STEEL, w=8) + p('M-40-90v40', st=ORANGE, w=5) + p('M-40-46q10 14 0 20-10-6 0-20Z', WATER) + p('M-92-92l-42 12v84l42-8Z', '#F7F9FC', STEEL, 3) + p('M92-92l42 12v84l-42-8Z', '#F7F9FC', STEEL, 3),
    'heater': r(-36, -176, 72, 168, '#E9EFF5', 14, f' stroke="{STEEL}" stroke-width="3"') + r(-36, -60, 72, 10, ORANGE) + r(-14, -42, 28, 22, NAVY, 3) + p('M-16-176v-40M16-176v-60', st='#C77B47', w=7) + p('M22-30q14 14 8 28', st=WATER, w=6) + r(-30, -8, 60, 8, NAVY),
    'washer': r(-52, -118, 104, 116, '#fff', 8, f' stroke="{STEEL}" stroke-width="3"') + r(-52, -118, 104, 24, '#DCE6F0', 6) + c(0, -46, 34, NAVY2) + c(0, -46, 24, '#BFE0F8') + p('M-23-42q12-10 23 0t23 0a24 24 0 0 1-46 0Z', WATER) + c(34, -106, 6, ORANGE),
    'toilet': r(-20, -110, 60, 52, '#fff', 6, f' stroke="{STEEL}" stroke-width="3"') + p('M-54-62h94q0 34-36 38v20h-34v-20q-24-6-24-38Z', '#fff', STEEL, 3) + r(-56, -68, 80, 9, NAVY2, 4),
    'floordrain': '<ellipse cx="0" cy="4" rx="40" ry="10" fill="#0B1F3A"/><ellipse cx="0" cy="3" rx="31" ry="7" fill="#5B4A36"/>' + p('M-20 3h40M0-2v10', st=STEEL, w=3),
    'tech': c(0, -186, 19, '#D9A583') + p('M-22-190q0-24 22-24t22 24Z', ORANGE) + r(-26, -192, 52, 6, ORANGE, 3) + p('M-30-162h60l6 78h-72Z', NAVY2) + p('M-30-162h60l3 34h-66Z', ORANGE) + p('M-30-84h26l-2 82h-26ZM4-84h28l4 82H8Z', NAVY) + p('M28-150l34 44 26-12', st=NAVY2, w=15) + c(90, -119, 8, '#D9A583') + p('M-28-150l-16 54', st=NAVY2, w=15) + c(-45, -92, 8, '#D9A583') + r(-36, -8, 30, 8, '#081629', 3) + r(6, -8, 32, 8, '#081629', 3),
    'suit': c(0, -184, 24, '#fff', f' stroke="{STEEL}" stroke-width="3"') + r(-15, -196, 30, 15, WATER, 6) + r(-9, -180, 18, 13, ORANGE, 4) + p('M-34-160h68l6 82H-40Z', '#fff', STEEL, 3) + p('M-38-80h34l-2 78h-28ZM4-80h34l-2 78H8Z', '#fff', STEEL, 3) + p('M0-160v80', st=STEEL, w=3) + p('M30-148l34 42 28-10', st='#fff', w=17) + p('M-32-148l-18 56', st='#fff', w=17) + c(94, -117, 10, ORANGE) + c(-51, -88, 10, ORANGE) + r(-36, -8, 32, 9, NAVY, 3) + r(6, -8, 32, 9, NAVY, 3),
    'boxes': r(-70, -56, 68, 56, '#D3A877') + r(4, -56, 62, 56, '#C79A67') + r(-40, -112, 70, 54, '#DDB586') + p('M-36-56v20M35-56v20M-5-112v20', st=ORANGE, w=9),
    'rack': p('M-70 0v-150M70 0v-150M-70-140H70M-70-94H70M-70-48H70', st=STEEL, w=6) + r(-54, -132, 44, 32, '#fff', 0, f' stroke="{NAVY}" stroke-width="3"') + p('M-50-104l12-14 10 8 14-16v22Z', WATER) + r(6, -132, 44, 32, '#fff', 0, f' stroke="{NAVY}" stroke-width="3"') + c(28, -118, 8, ORANGE) + r(-56, -86, 16, 32, NAVY2) + r(-38, -82, 14, 28, ORANGE) + r(-22, -88, 14, 34, '#B0410B') + r(8, -72, 48, 18, '#D3A877') + r(-54, -30, 104, 24, NAVY2, 4),
    'clipboard': r(-50, -140, 100, 136, '#C79A67', 6) + r(-40, -126, 80, 114, '#fff') + r(-20, -148, 40, 18, STEEL, 4) + p('M-30-104h34M-30-82h34M-30-60h34M-30-38h34', st='#A9BCCF', w=6) + p('M14-104l6 6 10-12M14-82l6 6 10-12M14-60l6 6 10-12', st='#1E6B45', w=5) + c(22, -38, 6, ORANGE),
    'ladder': p('M-34 0L-8-180M34 0L8-180M-29-36h58M-24-72h48M-19-108h38M-13-144h26', st=ORANGE, w=8),
    'drywall': p('M-70 0l14-140h110l-14 140Z', '#E3E8EE', STEEL, 3) + p('M-56 0l14-140h110L54 0Z', '#F7F9FC', STEEL, 3),
    'paint': r(-24, -44, 48, 44, STEEL, 4) + r(-24, -44, 48, 12, ORANGE, 3) + p('M-24-40q24-40 48 0', st=NAVY, w=3) + p('M40 0l40-120', st=NAVY, w=7) + r(58, -146, 56, 26, ORANGE, 8),
    'planks': p('M-90 0h180l-20-16h-180Z', '#A87950') + p('M-80-18h170l-18-14h-170Z', '#C4966C') + p('M-90-34h160l-18-12h-160Z', '#B98B63'),
    'bin': p('M-34-84h68l-8 84h-52Z', '#D7263D') + r(-40, -96, 80, 14, '#A91B2E', 4) + c(0, -44, 17, '#fff') + p('M0-55v22M-10-38l20-12M10-38l-20-12', st='#A91B2E', w=4),
    'bags': p('M-60 0q-14-54 22-64l-8-16h28l-8 16Q14-54 0 0Z', '#2B3647') + p('M6 0Q-6-44 26-52l-6-14h26l-8 14Q74-44 62 0Z', '#3A4C63'),
    'sponge': r(-44, -34, 88, 34, ORANGE, 6) + r(-44, -12, 88, 12, '#3A4048', 4) + c(-20, -22, 4, '#D95F0E') + c(8, -24, 5, '#D95F0E') + c(28, -20, 3, '#D95F0E'),
    'desk': r(-100, -72, 200, 10, NAVY) + r(-92, -62, 10, 62, STEEL) + r(82, -62, 10, 62, STEEL) + r(-46, -134, 84, 52, NAVY, 4) + r(-40, -128, 72, 40, '#BFE0F8') + r(-10, -82, 12, 10, STEEL) + r(50, -62, 32, 44, '#DCE6F0', 0, f' stroke="{STEEL}" stroke-width="2"'),
    'shelves': r(-90, -170, 180, 170, '#EDF2F7', 0, f' stroke="{STEEL}" stroke-width="4"') + p('M-90-116H90M-90-60H90', st=STEEL, w=5) + ''.join(r(x, y, 20, 32, k, 3) for x, y, k in [(-78, -150, ORANGE), (-52, -150, NAVY2), (-26, -150, WATER), (8, -150, ORANGE), (34, -150, NAVY2), (-78, -94, NAVY2), (-40, -94, ORANGE), (-6, -94, WATER), (46, -94, NAVY2)]),
    'stairs': p('M-110 0v-30h40v-30h40v-30h40v-30h40v-30h60V0Z', '#D3DEE9', STEEL, 3) + p('M-100-66L80-196', st=NAVY, w=8),
    'sump': '<ellipse cx="0" cy="2" rx="52" ry="14" fill="#5E6E80"/><ellipse cx="0" cy="0" rx="42" ry="10" fill="#4FA3E3"/>' + r(-16, -46, 32, 48, NAVY, 5) + p('M0-46v-110h70', st='#E9EFF5', w=11),
    'house': r(-150, -100, 300, 100, '#F0DFC4') + r(-150, -116, 190, 18, '#C9B08B') + p('M30-100l70-46 70 46Z', '#B4623C') + r(-116, -76, 52, 40, '#BFE0F8', 0, f' stroke="{NAVY}" stroke-width="4"') + r(-26, -80, 40, 80, NAVY2) + c(6, -40, 4, ORANGE) + r(66, -76, 62, 40, '#BFE0F8', 0, f' stroke="{NAVY}" stroke-width="4"') + r(-110, -146, 54, 30, STEEL, 3) + c(-83, -131, 10, NAVY),
    'building': r(-140, -190, 280, 190, '#DCE6F0') + r(-140, -202, 280, 14, NAVY) + ''.join(r(x, y, 40, 32, WATER if (x + y) % 3 else '#BFE0F8') for x in (-120, -66, 24, 80) for y in (-174, -126)) + r(-120, -76, 90, 76, '#BFE0F8', 0, f' stroke="{NAVY}" stroke-width="4"') + r(-6, -76, 126, 76, '#BFE0F8', 0, f' stroke="{NAVY}" stroke-width="4"') + r(-140, -92, 280, 16, ORANGE),
    'saguaro': p('M0 0v-170M0-70h-30v-44M0-96h30v-42', st='#3F7A5C', w=20),
    'tree': p('M-130-8q60-34 120-26l70-20', st='#6B4B32', w=18) + p('M-10-34q30-60 90-60 54 10 44 50-20 40-70 34-40 4-64-24Z', '#3F7A5C'),
    'sandbags': ''.join(f'<ellipse cx="{x}" cy="{y}" rx="30" ry="13" fill="{k}"/>' for x, y, k in [(-62, -12, '#C4A878'), (-4, -12, '#B99C6B'), (54, -12, '#C4A878'), (-34, -34, '#B99C6B'), (26, -34, '#C4A878'), (-4, -56, '#B99C6B')]),
    'tarp': p('M-100-10q50-18 100 0t100 0l-20-70q-40 14-80 0t-80 0Z', WATER) + p('M-80-80q40 14 80 0t80 0', st=NAVY2, w=4),
    'extinguisher': r(-20, -96, 40, 94, '#D7263D', 14) + r(-9, -114, 18, 20, NAVY) + p('M8-108q40 0 32 46', st=NAVY, w=7),
    'fogger': r(-46, -52, 92, 42, NAVY2, 10) + c(-20, -4, 9, NAVY) + c(26, -4, 9, NAVY) + r(40, -44, 34, 22, ORANGE, 4) + p('M84-34q18-14 34 0t34 0M84-52q18-14 34 0t34 0', st='#C7D8EA', w=8),
    'hamper': p('M-46-78h92l-12 78h-68Z', '#EDE3D0', '#CBB49F', 3) + p('M-46-78q16-34 40-20t52 20Z', WATER) + p('M-20-80q20-26 44 0Z', ORANGE),
    'puddle': '<ellipse cx="0" cy="22" rx="120" ry="18" fill="#4FA3E3" opacity=".85"/>' + p('M-60 18h50M10 28h46', st='#BFE0F8', w=5),
    'dirtypuddle': '<ellipse cx="0" cy="22" rx="120" ry="18" fill="#7A6546" opacity=".9"/>' + p('M-60 18h50M10 28h46', st='#A48D68', w=5),
    'bedframe': r(-110, -44, 220, 30, '#F7F9FC', 6, f' stroke="{STEEL}" stroke-width="3"') + r(-122, -110, 16, 110, NAVY) + r(106, -60, 14, 60, NAVY) + r(-98, -64, 60, 24, WATER, 8) + r(-30, -58, 136, 22, NAVY2, 6),
    # Wall items, drawn around their own centre.
    'window': r(-76, -62, 152, 124, '#CFE6F8', 0, f' stroke="#fff" stroke-width="10"') + p('M-71 40l40-46 26 24 34-40 42 62Z', '#B98B7A') + p('M-71 57v-14h142v14Z', '#D9BE98') + c(44, -34, 11, ORANGE),
    'stormwindow': r(-76, -62, 152, 124, '#5C6F86', 0, ' stroke="#fff" stroke-width="10"') + p('M-50-44l-12 26M-14-50l-12 26M24-44l-12 26M56-50l-12 26M-34 0l-12 26M4-6l-12 26M42 0l-12 26', st='#BFE0F8', w=4) + p('M20-56l-18 34h16l-14 30', st='#FFD166', w=6),
    'stain': '<ellipse cx="0" cy="0" rx="86" ry="40" fill="#C9A36A" opacity=".5"/><ellipse cx="0" cy="0" rx="58" ry="25" fill="#B98B52" opacity=".5"/>' + p('M0 40q12 20 0 28-12-8 0-28Z', WATER),
    'moldpatch': ''.join(c(x, y, q, k, ' opacity=".8"') for x, y, q, k in [(-46, 20, 18, '#3E5247'), (-16, 32, 24, '#2F4038'), (20, 24, 20, '#4A6154'), (48, 38, 15, '#3E5247'), (-34, -8, 11, '#5E786A'), (4, -4, 13, '#3E5247'), (34, -12, 8, '#5E786A'), (-60, 44, 13, '#2F4038'), (-6, -30, 6, '#5E786A'), (62, 8, 7, '#4A6154')]),
    'sootmark': p('M-60 90q-20-90 10-130T-10-110q-6 50 26 40T60-90q24 70 10 110t-14 70Z', '#2B2F36', extra=' opacity=".72"') + p('M-30 90q-6-60 20-90 30 40 30 90Z', '#14171C', extra=' opacity=".6"'),
    'outlet': r(-16, -24, 32, 48, '#fff', 5, f' stroke="{STEEL}" stroke-width="3"') + p('M-5-10v8M5-10v8M-5 8v8M5 8v8', st=NAVY, w=3),
    'vent': r(-52, -22, 104, 44, '#fff', 3, f' stroke="{STEEL}" stroke-width="3"') + p('M-42-10h84M-42 0h84M-42 10h84', st=STEEL, w=4),
    'pipe': p('M0-200V-6', st='#C77B47', w=15) + p('M0-14v24', st=STEEL, w=20) + p('M12 0q40-14 60 20M10 6q30 4 38 34M-10 4q-26 6-30 34', st=WATER, w=6),
    'frames': r(-70, -40, 60, 76, '#fff', 0, f' stroke="{NAVY}" stroke-width="7"') + p('M-62 26l20-28 12 12 14-16v32Z', WATER) + r(10, -30, 56, 56, '#fff', 0, f' stroke="{ORANGE}" stroke-width="7"') + c(38, -2, 13, NAVY2),
    'zip': p('M-90-150H90V150H-90Z', '#DCEBF7', STEEL, 4, ' opacity=".78"') + p('M-50 150V-90q0-22 22-22h56q22 0 22 22v240', st=ORANGE, w=8),
    'readings': r(-70, -52, 140, 104, NAVY, 8) + p('M-54 34L-26 6-2 14 22-14 54-30', st=ORANGE, w=6) + p('M-54 38H56', st=STEEL, w=3),
}
WALL = {'window': 34, 'stormwindow': 34, 'stain': 12, 'moldpatch': 60, 'sootmark': 50, 'outlet': 64, 'vent': 14, 'pipe': 40, 'frames': 34, 'zip': 47, 'readings': 32}


def moisture(w, floor, rnd, peak):
    """Dot map of the wall: larger and darker means wetter."""
    out, step = [], w / 11
    y = step * .7
    while y < floor - step * .5:
        for i in range(11):
            x = step * (i + .5)
            d = ((x / w - peak) * 1.5) ** 2 + ((floor - y) / floor * 1.05) ** 2
            v = max(0, 1 - d ** .5) + rnd.random() * .05
            k = '#17508A' if v > .68 else '#3E8FD0' if v > .45 else '#9CCBF0' if v > .22 else '#C9D8E7'
            out.append(c(round(x), round(y), round(step * (.1 + .27 * v), 1), k))
        y += step
    return ''.join(out)


def walls(kind, w, floor, rnd):
    if kind in ('sky', 'storm'):
        top, hill = ('#CFE6F8', '#B98B7A') if kind == 'sky' else ('#41556E', '#2E3F55')
        s = r(0, 0, w, floor, top) + p(f'M0 {floor}V{floor*.74:.0f}L{w*.2:.0f} {floor*.5:.0f} {w*.34:.0f} {floor*.66:.0f} {w*.52:.0f} {floor*.44:.0f} {w*.7:.0f} {floor*.68:.0f} {w*.86:.0f} {floor*.56:.0f} {w} {floor*.7:.0f}V{floor}Z', hill)
        if kind == 'storm':
            s += ''.join(f'<ellipse cx="{w*x:.0f}" cy="{floor*y:.0f}" rx="{w*.19:.0f}" ry="{floor*.09:.0f}" fill="#2A3A50"/>' for x, y in ((.12, .09), (.36, .05), (.6, .1), (.86, .06)))
            d = ''.join(f'M{rnd.randint(0, w)} {rnd.randint(int(floor*.18), int(floor*.8))}l-10 26' for _ in range(46))
            s += p(d, st='#8FB4D6', w=3) + p(f'M{w*.7:.0f} {floor*.12:.0f}l-26 {floor*.16:.0f}h22l-20 {floor*.15:.0f}', st='#FFD166', w=7)
        else:
            s += c(w * .82, floor * .2, w * .05, ORANGE)
        return s
    base = {'soot': '#C9CDD3', 'tiled': '#F4F8FB', 'dark': '#D5DEE8'}.get(kind, '#EAF1F8')
    s = r(0, 0, w, floor, base)
    if kind.startswith('moist'):
        s += moisture(w, floor, rnd, {'moistl': .2, 'moistr': .8}.get(kind, .5))
    if kind == 'dry':
        step = w / 11
        s += ''.join(c(round(step * (i + .5)), round(step * (j + .7)), round(step * .1, 1), '#C9D8E7') for i in range(11) for j in range(int(floor / step)))
    if kind == 'studs':
        cut = floor * .52
        s += r(0, round(cut), w, round(floor - cut), '#8B6B4C') + ''.join(r(round(w * i / 6 + w * .02), round(cut), round(w * .045), round(floor - cut), '#D9B98E') for i in range(6)) + r(0, round(floor - 18), w, 18, '#C9A577') + p(f'M0 {cut:.0f}H{w}', st='#fff', w=6)
    if kind == 'tiled':
        t = w / 9
        s += p(''.join(f'M0 {t*i:.0f}H{w}' for i in range(1, int(floor / t) + 1)) + ''.join(f'M{t*i:.0f} 0V{floor:.0f}' for i in range(1, 9)), st='#D3DEE9', w=2)
    if kind == 'soot':
        s += p(f'M0 0H{w}V{floor*.28:.0f}Q{w*.75:.0f} {floor*.44:.0f} {w*.5:.0f} {floor*.3:.0f}T0 {floor*.36:.0f}Z', '#4B515A', extra=' opacity=".6"') + p(f'M0 0H{w}V{floor*.12:.0f}Q{w*.6:.0f} {floor*.26:.0f} 0 {floor*.16:.0f}Z', '#2B2F36', extra=' opacity=".6"')
    if kind not in ('studs',):
        s += r(0, round(floor - 14), w, 14, '#fff')
    return s


def floors(kind, w, h, floor):
    wet = kind.endswith('+water') or kind.endswith('+sewage')
    base = kind.split('+')[0]
    s = r(0, round(floor), w, round(h - floor), FLOORS[base])
    if base in ('tile', 'wood'):
        a, b = floor + (h - floor) * .33, floor + (h - floor) * .67
        s += p(f'M0 {a:.0f}H{w}M0 {b:.0f}H{w}' + ''.join(f'M{w*x:.0f} {y0:.0f}V{y1:.0f}' for x, y0, y1 in ((.2, floor, a), (.52, floor, a), (.84, floor, a), (.34, a, b), (.7, a, b), (.12, b, h), (.5, b, h), (.88, b, h))), st='#00000022', w=2)
    if wet:
        k, l = ('#4FA3E3', '#BFE0F8') if kind.endswith('water') else ('#7A6546', '#A48D68')
        t = floor + (h - floor) * .1
        s += p(f'M0 {t:.0f}q{w*.125:.0f}-12 {w*.25:.0f} 0t{w*.25:.0f} 0 {w*.25:.0f} 0 {w*.25:.0f} 0V{h}H0Z', k, extra=' opacity=".88"') + p(f'M{w*.1:.0f} {floor+(h-floor)*.4:.0f}h{w*.16:.0f}M{w*.56:.0f} {floor+(h-floor)*.34:.0f}h{w*.2:.0f}M{w*.3:.0f} {floor+(h-floor)*.7:.0f}h{w*.18:.0f}M{w*.74:.0f} {floor+(h-floor)*.76:.0f}h{w*.12:.0f}', st=l, w=5)
    return s


def scene(spec, w, h):
    head, _, tail = spec.partition('|')
    wall, floor_kind = head.split()
    floor = round(h * .8)
    rnd = random.Random(spec)
    unit = min(w, h) / 420
    body = [walls(wall, w, floor, rnd), floors(floor_kind, w, h, floor)]
    for tok in tail.split():
        name, _, pos = tok.partition('@')
        pos, _, y = pos.partition('^')
        x, _, k = pos.partition('*')
        k = float(k or 1) * unit
        yy = h * float(y) / 100 if y else h * WALL[name] / 100 if name in WALL else floor + (h - floor) * .34
        if name in ('puddle', 'dirtypuddle', 'floordrain') and not y:
            yy = floor + (h - floor) * .4
        body.append(f'<g transform="translate({w*float(x)/100:.0f} {yy:.0f}) scale({k:.2f})">{ITEMS[name]}</g>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">' + ''.join(body) + '</svg>\n'


if __name__ == '__main__':  # contact sheet: python3 scenes.py > sheet.html
    print('<body style="margin:0;font:12px sans-serif;display:flex;flex-wrap:wrap;background:#fff">')
    for n in ITEMS:
        print(f'<div style="width:200px">{n}{scene(f"plain tile | {n}@50*1.3", 400, 400).replace("<svg", "<svg style=width:196px;height:196px")}</div>')
    for n in 'plain moist dry studs tiled soot sky storm dark'.split():
        print(f'<div style="width:200px">{n}{scene(f"{n} tile+water |", 400, 400).replace("<svg", "<svg style=width:196px;height:196px")}</div>')
