# -*- coding: utf-8 -*-
"""b1・x1「ブレッドボードの穴のつながり」の図。

2026-11-28 描きなおし（もとの図のスクリプトは残っていなかった）。
- 実物と同じく、上と下の両方に **− と ＋ の電源レールが1本ずつ**（上から −・＋ ／ −・＋。bb.py と同じ順）
- 「たて5つが中でつながっている」グループの囲みを、**すべての列**に描く
"""
import sys
sys.path.insert(0, "tools")
sys.stdout.reconfigure(encoding="utf-8")
from fig import *

RAIL_RED, RAIL_BLUE = (226, 80, 60), (52, 120, 200)
TINT_RED, TINT_BLUE = (253, 236, 232), (230, 240, 251)
BOARD, EDGE, HOLE = (248, 248, 244), (222, 226, 226), (214, 220, 222)

COLS = 20
X0, STEP = 101, 33                      # 1列目の x と、列の間かく
def cx(i): return X0 + STEP * i

BX0, BX1 = 52, 778                      # ブレッドボードの左右
Y_RT = (98, 132)                        # 上のレール（−, ＋）
Y_TOP = [178 + 20 * k for k in range(5)]  # 上半分の5行
Y_GROOVE = 286
Y_BOT = [312 + 20 * k for k in range(5)]  # 下半分の5行
Y_RB = (440, 474)                       # 下のレール（−, ＋）
BY0, BY1 = 66, 500

im, d = canvas(1200, 560)
center(d, 590, 14, "ブレッドボードの穴のつながり", bold(26))
d.rounded_rectangle([BX0, BY0, BX1, BY1], radius=12, fill=BOARD, outline=EDGE, width=3)

def rail(y, sign):
    col, tint = (RAIL_BLUE, TINT_BLUE) if sign == "−" else (RAIL_RED, TINT_RED)
    d.rounded_rectangle([cx(0) - 16, y - 13, cx(COLS - 1) + 16, y + 13], radius=13,
                        fill=tint, outline=col, width=3)
    for i in range(COLS):
        d.ellipse([cx(i) - 6, y - 6, cx(i) + 6, y + 6], fill=WHITE, outline=col, width=2)
    middle(d, 70, y, sign, bold(26), col)

def groups(ys):
    for i in range(COLS):
        x = cx(i)
        d.rounded_rectangle([x - 13, ys[0] - 15, x + 13, ys[-1] + 15], radius=12,
                            fill=SOFT, outline=TEAL, width=2)
        for y in ys:
            d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=TEAL)

rail(Y_RT[0], "−"); rail(Y_RT[1], "＋")
groups(Y_TOP)
d.line([BX0, Y_GROOVE, BX1, Y_GROOVE], fill=EDGE, width=4)
groups(Y_BOT)
rail(Y_RB[0], "−"); rail(Y_RB[1], "＋")

# 右の説明
TX = 812
def note(y, lines, col, ax=None):
    if ax is not None:
        arrow(d, TX - 8, y, ax, y, fill=col, width=3, head=10)
    h = 26 * len(lines)
    for k, ln in enumerate(lines):
        d.text((TX, y - h / 2 + 26 * k), ln, font=bold(19), fill=col)

note(Y_RT[0], ["−レールは 横にぜんぶつながる"], RAIL_BLUE, cx(COLS - 1) + 20)
note(Y_RT[1], ["＋レールも 横にぜんぶつながる"], RAIL_RED, cx(COLS - 1) + 20)
note(sum(Y_TOP) / 5, ["たて5つ が", "中でつながっている"], DARKTEAL, cx(COLS - 1) + 17)
note(sum(Y_BOT) / 5, ["みぞをまたぐと", "べつのグループ"], DARKTEAL, cx(COLS - 1) + 17)
note(Y_RB[0], ["下の −レールも 横につながる"], RAIL_BLUE, cx(COLS - 1) + 20)
note(Y_RB[1], ["下の ＋レールも 横につながる"], RAIL_RED, cx(COLS - 1) + 20)
center(d, 590, 516, "同じグループなら、どの穴にさしても同じこと。上と下のレールは つながっていない", reg(21), GRAY)

for ch in ("b1_led", "x1_parts"):
    save(im, ch, "breadboard.png")
