"""Draws every illustration in this folder, once in English and once in Chinese.

Run from anywhere:  python docs/assets/draw.py
The progress picture counts the [x] and [ ] boxes in docs/roadmap.md, so run this
again after ticking a box there. Needs only the Python standard library.
"""
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROADMAP = HERE.parent / "roadmap.md"

INK, SOFT, LINE, PANEL = "#1F2A44", "#5B6780", "#C9D3E3", "#F6F9FE"
BLUE, GREEN, ORANGE, RED, STEEL = "#2F80ED", "#27AE60", "#F2994A", "#E5484D", "#AEB9CB"
FONT = "'Segoe UI',Roboto,'Helvetica Neue',Arial,'PingFang SC','Microsoft YaHei','Noto Sans CJK SC',sans-serif"


# ---------------------------------------------------------------- basic shapes

def text(x, y, s, size=18, color=INK, anchor="middle", bold=False):
    weight = ' font-weight="700"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}"{weight}>{s}</text>'


def label(x, y, title, note, anchor="middle", color=INK):
    return text(x, y, title, 19, color, anchor, True) + text(x, y + 23, note, 16, SOFT, anchor)


def rect(x, y, w, h, fill, r=6, stroke="none", sw=2, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def circle(x, y, r, fill="none", stroke="none", sw=2, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def line(x1, y1, x2, y2, color=SOFT, sw=2, extra=""):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" {extra}/>'


def path(d, color=INK, sw=3, fill="none", extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def tick(x, y, s=1.0, color=GREEN):
    return circle(x, y, 13 * s, color) + path(f"M{x-6*s} {y} l{4.5*s} {5*s} l{8*s} {-9*s}", "#fff", 3 * s)


def cross(x, y, s=1.0, color=RED):
    return circle(x, y, 13 * s, color) + path(f"M{x-5*s} {y-5*s} l{10*s} {10*s} M{x+5*s} {y-5*s} l{-10*s} {10*s}", "#fff", 3 * s)


def arrow(x1, y1, x2, y2, color, sw=6):
    a = math.atan2(y2 - y1, x2 - x1)
    h = sw * 2.4
    bx, by = x2 - h * math.cos(a), y2 - h * math.sin(a)
    px, py = h * 0.7 * math.sin(a), -h * 0.7 * math.cos(a)
    head = f'<polygon points="{x2:.1f},{y2:.1f} {bx+px:.1f},{by+py:.1f} {bx-px:.1f},{by-py:.1f}" fill="{color}"/>'
    return line(x1, y1, f"{bx:.1f}", f"{by:.1f}", color, sw) + head


def car_top(cx, cy, s=1.0, facing=0):
    """The car from above. facing=0 points up, 90 points right."""
    b = "".join(rect(x, y, 14, 34, INK, 4) for x in (-45, 31) for y in (-46, 14))
    b += rect(-32, -55, 64, 110, "#DDE5F1", 10, STEEL, 2)
    b += rect(-20, 6, 40, 34, "#fff", 5, STEEL, 2) + circle(0, -26, 15, INK) + circle(0, -26, 6, BLUE)
    return f'<g transform="translate({cx} {cy}) rotate({facing}) scale({s})">{b}</g>'


def car_side(x, y, s=1.0):
    """A small car from the side, front to the right. (x, y) is where the wheels touch the road."""
    b = rect(-34, -34, 68, 7, STEEL, 3) + rect(-34, -20, 68, 7, STEEL, 3)
    b += line(-28, -28, -28, -20, "#C79A3B", 3) + line(28, -28, 28, -20, "#C79A3B", 3)
    b += rect(-28, -45, 24, 11, GREEN, 3) + rect(0, -42, 18, 8, "#fff", 3, STEEL, 1.5)
    b += line(24, -34, 24, -46, "#C79A3B", 3) + rect(14, -58, 20, 12, INK, 4)
    b += "".join(circle(wx, -9, 10, INK) + circle(wx, -9, 5, BLUE) for wx in (-20, 20))
    return f'<g transform="translate({x} {y}) scale({s})">{b}</g>'


def save(name, lang, w, h, title, body, panel=True):
    bg = rect(1, 1, w - 2, h - 2, PANEL, 18, LINE, 2) if panel else ""
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" '
           f'font-family="{FONT}"><title>{title}</title>{bg}{body}</svg>\n')
    out = HERE / (f"{name}.{lang}.svg" if lang else f"{name}.svg")
    out.write_text(svg, encoding="utf-8", newline="\n")
    print("wrote", out.name)


# ---------------------------------------------------------------- the pictures

def car_parts(lang):
    t = {
        "en": ["The parts of the car, seen from the side", "You", "with a PS5 controller", "Bluetooth",
               "Raspberry Pi 5", "the brain", "Power bank", "feeds the brain", "360° laser scanner", "looks all around",
               "Front laser sensor", "measures straight ahead", "Motor battery", "feeds the wheels",
               "Motor driver", "boosts the signals", "Four motors and wheels", "the legs", "front"],
        "zh": ["小车的组成，侧面图", "你", "拿着 PS5 手柄", "蓝牙",
               "树莓派 5", "大脑", "充电宝", "给大脑供电", "360° 激光雷达", "看四周一整圈",
               "车头激光传感器", "测正前方的距离", "电机电池", "给轮子供电",
               "电机驱动板", "把微弱信号变成动力", "四个电机和车轮", "腿", "车头"],
    }[lang]
    b = rect(40, 505, 920, 6, LINE, 3)
    # controller and radio link
    b += path("M96 40 h70 q22 0 26 26 l6 34 q2 20 -16 20 q-12 0 -20 -16 l-4 -8 h-54 l-4 8 q-8 16 -20 16 q-18 0 -16 -20 l6 -34 q4 -26 26 -26 z", INK, 3, "#fff")
    b += circle(105, 68, 9, BLUE) + circle(157, 68, 9, BLUE) + label(131, 146, t[1], t[2])
    b += path("M206 62 C 280 50 336 100 342 172", BLUE, 3, extra='stroke-dasharray="3 9"') + text(338, 70, t[3], 16, BLUE)
    # decks and posts
    b += "".join(rect(x, 247, 9, 93, "#C79A3B", 2) for x in (276, 668)) + "".join(rect(x, 172, 8, 65, "#C79A3B", 2) for x in (650, 712))
    b += rect(250, 236, 500, 13, STEEL, 4) + rect(250, 340, 500, 13, STEEL, 4) + rect(628, 162, 124, 11, INK, 3)
    # upper deck
    b += rect(292, 192, 120, 44, GREEN, 6) + rect(300, 178, 30, 14, STEEL, 2) + rect(336, 178, 30, 14, STEEL, 2)
    b += rect(436, 198, 140, 38, "#fff", 9, STEEL, 2.5) + circle(556, 217, 5, GREEN)
    b += rect(648, 122, 84, 40, "#2C3853", 6) + rect(658, 90, 64, 34, INK, 10) + rect(664, 102, 52, 8, BLUE, 4)
    # lower deck
    b += rect(300, 296, 126, 44, ORANGE, 7) + rect(448, 292, 130, 48, "#2C3853", 6) + "".join(rect(462 + 26 * i, 300, 18, 14, ORANGE, 2) for i in range(4))
    b += rect(706, 298, 44, 36, INK, 5) + circle(746, 316, 8, RED)
    # wheels
    for x in (345, 655):
        b += circle(x, 440, 66, INK) + circle(x, 440, 40, BLUE) + circle(x, 440, 9, "#fff")
        b += "".join(line(x + 12 * math.cos(a), round(440 + 12 * math.sin(a), 1), round(x + 36 * math.cos(a), 1), round(440 + 36 * math.sin(a), 1), "#CFE1FB", 4) for a in [k * math.pi / 4 for k in range(8)])
    # what the sensors look at
    b += line(758, 316, 940, 316, RED, 3, 'stroke-dasharray="10 8"')
    b += path("M738 104 q26 6 0 14 M752 94 q46 16 0 34 M766 84 q66 26 0 54", BLUE, 3)
    # labels
    b += line(236, 218, 288, 218) + label(228, 214, t[4], t[5], "end")
    b += line(506, 150, 506, 194) + label(506, 112, t[6], t[7])
    b += label(690, 46, t[8], t[9]) + label(774, 262, t[10], t[11], "start")
    b += line(236, 318, 296, 318) + label(228, 314, t[12], t[13], "end")
    b += line(513, 344, 513, 398) + label(500, 422, t[14], t[15])
    b += line(236, 440, 276, 440) + label(228, 436, t[16], t[17], "end")
    b += arrow(790, 460, 900, 460, INK, 5) + text(845, 446, t[18], 17, INK, bold=True)
    save("car-parts", lang, 1000, 530, t[0], b)


def read_progress():
    """Return [(done, total), ...] for each phase heading in the roadmap."""
    phases = []
    for row in ROADMAP.read_text(encoding="utf-8").splitlines():
        if re.match(r"## .*Phase \d", row):
            phases.append([0, 0])
        elif phases and re.match(r"- \[[ x]\]", row):
            phases[-1][1] += 1
            phases[-1][0] += row[3] == "x"
    return phases


def progress(lang):
    names = {
        "en": [("Build", "the car"), ("Drive", "safely"), ("Count", "wheel turns"), ("Hold a", "steady speed"),
               ("React to", "surroundings"), ("See with", "a camera"), ("ROS 2", "robot tools"), ("Drive", "itself")],
        "zh": [("组装", "小车"), ("安全", "行驶"), ("数轮子", "转数"), ("保持", "稳定速度"),
               ("对周围", "作出反应"), ("用摄像头", "看"), ("ROS 2", "机器人工具"), ("自动", "驾驶")],
    }[lang]
    phases = read_progress()
    assert len(phases) == len(names), "roadmap phases changed: update the names in draw.py"
    here = next(i for i, (d, n) in enumerate(phases) if d < n)
    done, total = map(sum, zip(*phases))
    b = rect(30, 128, 940, 44, "#46536E", 22) + line(56, 150, 944, 150, "#fff", 3, 'stroke-dasharray="16 14" opacity="0.55"')
    for i, ((a, c), (d, n)) in enumerate(zip(names, phases)):
        x, r, full = 80 + i * 120, 27, 2 * math.pi * 23
        finished = d == n
        b += circle(x, 150, r + 4, PANEL) + circle(x, 150, 23, GREEN if finished else "#fff", GREEN if finished else LINE, 7)
        if finished:
            b += path(f"M{x-10} 150 l7 8 l14 -16", "#fff", 5)
        else:
            if d:
                b += circle(x, 150, 23, "none", ORANGE, 7, f'stroke-dasharray="{full*d/n:.1f} {full:.1f}" transform="rotate(-90 {x} 150)"')
            b += text(x, 157, i, 20, INK if i == here else SOFT, bold=True)
        color = INK if i <= here else SOFT
        b += text(x, 208, a, 17, color, bold=True) + text(x, 229, c, 17, color, bold=True) + text(x, 254, f"{d} / {n}", 16, GREEN if finished else (ORANGE if d else SOFT), bold=bool(d))
    b += car_side(80 + here * 120, 112, 1.25)
    say = {"en": f"The car is here: {done} of {total} roadmap steps done", "zh": f"小车开到这里了：路线图 {total} 步已完成 {done} 步"}[lang]
    b += text(80 + here * 120 + 62, 78, say, 21, INK, "start", True)
    save("progress", lang, 1000, 280, say, b)


def sensors_view(lang):
    t = {
        "en": ["What each laser sensor sees, from above", "Front sensor: a laser tape measure", "360° scanner: a lighthouse",
               "wall: seen", "chair leg: missed", "seen", "seen", "cable on the floor: missed", "(it lies below the scan)"],
        "zh": ["两个激光传感器各看到什么，俯视图", "车头传感器：像激光卷尺", "360° 激光雷达：像灯塔",
               "墙：看得见", "椅子腿：看不见", "看得见", "看得见", "地上的电线：看不见", "（它比扫描面低）"],
    }[lang]
    b = line(500, 30, 500, 370, LINE) + text(250, 46, t[1], 20, INK, bold=True) + text(780, 46, t[2], 20, INK, bold=True)
    b += line(168, 200, 412, 200, RED, 4, 'stroke-dasharray="12 7"') + car_top(110, 200, 1, 90)
    b += rect(414, 90, 16, 220, SOFT, 3) + tick(422, 200) + text(404, 336, t[3], 17, GREEN, bold=True)
    b += circle(300, 148, 11, "#B98046") + cross(300, 116) + text(300, 92, t[4], 17, RED, bold=True)
    b += "".join(circle(780, 200, r, "none", BLUE, 2, f'opacity="{o}"') for r, o in ((80, .6), (112, .45), (144, .3)))
    b += "".join(line(780, 200, round(780 + 144 * math.cos(k * math.pi / 8)), round(200 + 144 * math.sin(k * math.pi / 8)), BLUE, 1.5, 'opacity="0.35"') for k in range(16))
    b += car_top(780, 226, 1, 0)
    b += rect(902, 120, 16, 110, SOFT, 3) + tick(910, 175) + text(930, 181, t[5], 17, GREEN, "start", True)
    b += circle(670, 122, 11, "#B98046") + tick(642, 122, .9) + text(622, 128, t[6], 17, GREEN, "end", True)
    b += path("M552 268 q30 -22 56 0 t56 0", INK, 5) + cross(612, 296) + text(612, 332, t[7], 17, RED, bold=True) + text(612, 354, t[8], 15, SOFT)
    save("sensors-view", lang, 1000, 385, t[0], b)


def steering(lang):
    t = {"en": ["How the car turns: the five commands", "Forward", "Backward", "Spin left", "Spin right", "Stop"],
         "zh": ["小车怎么转弯：五个命令", "前进", "后退", "原地左转", "原地右转", "停止"]}[lang]
    b = ""
    for i, (left, right) in enumerate(((1, 1), (-1, -1), (-1, 1), (1, -1), (0, 0))):
        x = 105 + i * 197.5
        b += car_top(x, 85)
        for side, v in ((-68, left), (68, right)):
            if v:
                b += arrow(x + side, 85 + 42 * v, x + side, 85 - 42 * v, GREEN if v > 0 else ORANGE, 7)
            else:
                b += rect(x + side - 9, 76, 18, 18, RED, 3)
        b += text(x, 178, t[i + 1], 20, INK, bold=True)
    save("steering", lang, 1000, 202, t[0], b)


def stick(lang):
    t = {"en": ["What the left stick does", "Forward", "Backward", "Spin", "left", "right", "Stop", "Push the left stick", "The direction pushed furthest wins.", "In the small middle zone the car stops,", "so letting go stops the car."],
         "zh": ["左摇杆怎么控制小车", "前进", "后退", "原地", "左转", "右转", "停止", "推动左摇杆", "哪个方向推得最多，就听哪个。", "在中间的小方块里小车停止，", "所以松手就会停下。"]}[lang]
    x, y, h, z = 180, 160, 128, 35
    b = f'<clipPath id="pad"><rect x="{x-h}" y="{y-h}" width="{2*h}" height="{2*h}" rx="26"/></clipPath><g clip-path="url(#pad)">'
    b += rect(x - h, y - h, 2 * h, 2 * h, "#D9F2E3", 0)
    b += f'<polygon points="{x-h},{y+h} {x+h},{y+h} {x},{y}" fill="#FDE6CF"/>'
    b += f'<polygon points="{x-h},{y-h} {x-h},{y+h} {x},{y}" fill="#DCE9FD"/><polygon points="{x+h},{y-h} {x+h},{y+h} {x},{y}" fill="#DCE9FD"/>'
    b += line(x - h, y - h, x + h, y + h, "#fff", 4) + line(x + h, y - h, x - h, y + h, "#fff", 4) + "</g>"
    b += rect(x - z, y - z, 2 * z, 2 * z, "#fff", 8, RED, 3) + text(x, y + 6, t[6], 18, RED, bold=True)
    b += text(x, y - 74, t[1], 19, "#1C7A43", bold=True) + text(x, y + 88, t[2], 19, "#B35F12", bold=True)
    b += text(x - 82, y - 4, t[3], 18, "#1D5BB0", bold=True) + text(x - 82, y + 18, t[4], 18, "#1D5BB0", bold=True)
    b += text(x + 82, y - 4, t[3], 18, "#1D5BB0", bold=True) + text(x + 82, y + 18, t[5], 18, "#1D5BB0", bold=True)
    b += text(360, 120, t[7], 24, INK, "start", True) + "".join(text(360, 160 + 28 * i, t[8 + i], 19, SOFT, "start") for i in range(3))
    save("stick", lang, 760, 320, t[0], b)


def blind_spot(lang):
    t = {"en": ["Drawn to scale: the beam against the space the car needs", "the space the car drives through: 230 mm wide", "laser beam: about 3 mm wide", "wall: found", "chair leg, 2 cm to the side: missed", "500 mm"],
         "zh": ["按真实比例画：光束和小车需要的空间", "小车要经过的空间：宽 230 mm", "激光束：约 3 mm 宽", "墙：能发现", "偏了 2 cm 的椅子腿：发现不了", "500 mm"]}[lang]
    b = rect(230, 60, 500, 230, "#FDEDD8", 0) + line(230, 60, 730, 60, ORANGE, 2, 'stroke-dasharray="8 6"') + line(230, 290, 730, 290, ORANGE, 2, 'stroke-dasharray="8 6"')
    b += "".join(rect(x, y, 70, 26, INK, 7) for x in (50, 145) for y in (44, 280)) + rect(24, 66, 206, 218, "#DDE5F1", 16, STEEL, 3) + circle(176, 175, 34, INK) + circle(176, 175, 13, BLUE) + rect(212, 160, 18, 30, INK, 4)
    b += rect(230, 173.5, 500, 3, RED, 0) + rect(730, 40, 20, 270, SOFT, 3) + tick(740, 175, 1.1) + text(766, 181, t[3], 19, GREEN, "start", True)
    b += circle(420, 142.5, 12.5, "#B98046") + cross(420, 108, 1.1) + text(446, 114, t[4], 17, RED, "start", True)
    b += text(480, 84, t[1], 17, "#A35A10") + text(480, 212, t[2], 18, RED, bold=True)
    b += arrow(300, 326, 232, 326, SOFT, 3) + arrow(660, 326, 728, 326, SOFT, 3) + line(300, 326, 430, 326, SOFT, 3) + line(530, 326, 660, 326, SOFT, 3) + text(480, 332, t[5], 18, SOFT, bold=True)
    save("blind-spot", lang, 1000, 350, t[0], b)


def message(lang):
    t = {"en": ["One message from the front sensor: 195 bytes", "start", "10 bytes", "twelve measurements, 15 bytes each", "end", "5 bytes", "inside one measurement", "distance", "+ 5 more values about the light that came back"],
         "zh": ["车头传感器的一条消息：195 字节", "开头", "10 字节", "十二次测量，每次 15 字节", "结尾", "5 字节", "一次测量里面", "距离", "+ 另外 5 个关于反射光的数值"]}[lang]
    b = rect(40, 60, 90, 60, "#46536E", 8) + text(85, 96, t[1], 18, "#fff", bold=True) + text(85, 146, t[2], 16, SOFT)
    b += "".join(rect(140 + i * 60, 60, 54, 60, BLUE if i else GREEN, 8) + text(167 + i * 60, 97, i + 1, 18, "#fff", bold=True) for i in range(12))
    b += text(497, 42, t[3], 19, INK, bold=True) + rect(860, 60, 90, 60, "#46536E", 8) + text(905, 96, t[4], 18, "#fff", bold=True) + text(905, 146, t[5], 16, SOFT)
    b += path("M140 126 L 240 176 M194 126 L 830 176", GREEN, 2, extra='stroke-dasharray="6 6"') + rect(240, 178, 590, 58, "#fff", 8, GREEN, 3)
    b += rect(246, 184, 130, 46, GREEN, 6) + text(311, 214, t[7], 19, "#fff", bold=True) + text(604, 213, t[8], 18, SOFT) + text(228, 213, t[6], 16, SOFT, "end")
    save("message", lang, 1000, 262, t[0], b)


def folder_icons():
    def card(name, title, color, inner):
        b = path("M30 52 q0 -14 14 -14 h52 l16 18 h84 q14 0 14 14 v84 q0 14 -14 14 h-152 q-14 0 -14 -14 z", color, 0, color)
        b += rect(30, 70, 180, 98, "#fff", 14, color, 5) + inner
        save(name, "", 240, 190, title, b, panel=False)
    card("folder-docs", "docs", BLUE, rect(62, 88, 52, 62, "#DCE9FD", 5) + rect(126, 88, 52, 62, "#DCE9FD", 5) + "".join(line(x, y, x + 32, y, BLUE, 4) for x in (72, 136) for y in (103, 118, 133)))
    card("folder-software", "software", GREEN, path("M90 98 l-22 21 l22 21 M150 98 l22 21 l-22 21 M130 92 l-20 54", GREEN, 8))
    pins = "".join(line(88 + 16 * i, 82, 88 + 16 * i, 92, ORANGE, 5) + line(88 + 16 * i, 146, 88 + 16 * i, 156, ORANGE, 5) for i in range(5))
    card("folder-hardware", "hardware", ORANGE, pins + rect(76, 92, 88, 54, "#FDE6CF", 8, ORANGE, 5) + circle(120, 119, 12, ORANGE))


if __name__ == "__main__":
    for language in ("en", "zh"):
        for picture in (car_parts, progress, sensors_view, steering, stick, blind_spot, message):
            picture(language)
    folder_icons()
