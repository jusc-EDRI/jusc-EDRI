"""Build the profile README.

Usage (from the repo root):   python3 tools/build_readme.py
Edit the panel, fields and notes below, re-run, commit README.md.

The big JUSTIN / SCOTT title is pre-rendered in tools/title-art.txt.
To re-render it (different size or threshold), open tools/font.html in
headless Chrome and copy the output into that file, e.g.:
  chrome --headless --virtual-time-budget=15000 --dump-dom \
    "file://$PWD/tools/font.html?cols=84&condense=0.72&th=0.3"
font.html draws the words in Shippori Mincho ExtraBold (Google Fonts,
needs network) and converts them to half-block characters.
"""
import os

E = "\x1b"
def fg(r, g, b): return f"{E}[38;2;{r};{g};{b}m"
def bg(r, g, b): return f"{E}[48;2;{r};{g};{b}m"
B, R0 = f"{E}[1m", f"{E}[0m"

OR = fg(255, 122, 0)      # amber/orange: primary
OR2 = fg(170, 70, 0)      # dark orange: shadow / rules
RED = fg(226, 32, 32)
GRN = fg(0, 190, 100)
DIM = fg(128, 128, 128)
TXT = R0                  # default fg: adapts to light/dark theme

W = 88

def vis(s):
    import re
    return len(re.sub(r"\x1b\[[0-9;]*m", "", s))

def pad(s, w=W):
    return s + " " * max(0, w - vis(s))

def stripes(w=W, phase=0):
    out = ""
    for i in range(w // 2):
        on = ((i + phase) // 2) % 2 == 0
        out += (fg(255, 176, 0) if on else fg(28, 28, 28)) + "██"
    return out + R0

# 5x7 pixel font drawn with half blocks (2 pixel rows per text row, roughly square pixels)
F = {
    "J": ["..###", "....#", "....#", "....#", "#...#", "#...#", ".###."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "I": ["###", ".#.", ".#.", ".#.", ".#.", ".#.", "###"],
    "N": ["#...#", "##..#", "##..#", "#.#.#", "#..##", "#..##", "#...#"],
    "C": [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    " ": ["...", "...", "...", "...", "...", "...", "..."],
}

def big(word):
    px = ["" for _ in range(8)]
    for ch in word:
        g = F[ch] + ["." * len(F[ch][0])]
        for r in range(8):
            px[r] += g[r] + ".."
    out = []
    for r in range(0, 8, 2):
        a, b = px[r], px[r + 1]
        line = "".join({("#", "#"): "█", ("#", "."): "▀", (".", "#"): "▄"}.get((x, y), " ") for x, y in zip(a, b))
        out.append(B + OR + line.rstrip() + R0)
    return out, len(px[0].rstrip("."))

def chip(text, ok):
    c = {True: bg(0, 150, 80), False: bg(200, 24, 24), "warn": bg(205, 120, 0)}[ok]
    return f"{c}{B}{fg(255,255,255)} {text} {R0}"

L = []
L.append(stripes())
L.append(pad(f"{OR}{B} SYS{R0}{DIM}::{R0}{OR}JS-01{R0}  {DIM}personnel file{R0}", W - 22) + f"{DIM}CLEARANCE {R0}{OR}{B}LEVEL-3{R0}")
L.append("")
art = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "title-art.txt"), encoding="utf-8").read()
art = art.split("\n", 1)[1]                      # drop FONT_OK marker
w1, w2 = [blk.strip("\n").split("\n") for blk in art.split("@@")]
L += [f"{B}{l}{R0}" for l in w1]
L += [f"{B}    {l}{R0}" for l in w2]
L.append("")
L.append(f"{OR2}" + "━" * W + R0)
L.append("")

# threat assessment panel
L.append(f" {OR}{B}▙ THREAT ASSESSMENT{R0}  {DIM}// continuous monitoring, all sectors{R0}")
L.append("")
threats = [("THREAT-01", 'rm -rf "$DIR"/', "set -u CAUGHT IT", True),
           ("THREAT-02", "awk, 312 COLUMNS", "LOAD-BEARING", "warn"),
           ("THREAT-03", "sed -i '' vs sed -i", "MAC DETECTED", False)]
cw = 26
top = lab = mid = bot = ""
for tid, name, verdict, ok in threats:
    top += f" {OR}┏{'━' * (cw - 2)}┓{R0} "
    lab += f" {OR}┃{R0}{DIM} {tid}{R0}" + " " * (cw - 3 - len(tid)) + f"{OR}┃{R0} "
    nm = f" {OR}┃{R0} {B}{name}{R0}" + " " * (cw - 3 - len(name)) + f"{OR}┃{R0} "
    mid += nm
    v = chip(verdict, ok)
    bot += f" {OR}┃{R0} " + v + " " * (cw - 3 - len(verdict) - 2) + f"{OR}┃{R0} "
    pass
rows = [top, lab, mid, bot, "".join(f" {OR}┗{'━' * (cw - 2)}┛{R0} " for _ in threats)]
L += ["  " + r for r in rows]
L.append(f"  {DIM} STATUS {R0}{OR}▸{R0} {B}ALL SECTORS NOMINAL{R0}  {DIM}→{R0}  {GRN}{B}exit 0{R0}   {DIM}(stderr: 2>/dev/null){R0}")
L.append("")
L.append(f"{OR2}" + "━" * W + R0)

def field(k, v):
    return f"  {OR}{k:<9}{R0}{DIM}│{R0} {v}"

L.append(field("NAME", f"{B}Justin Scott{R0}"))
L.append(field("HANDLE", "jusc-EDRI"))
L.append(field("DOMAIN", "misplacing apostrophe's"))
L.append(field("STATUS", f"{GRN}●{R0} reading PRs"))
L.append(field("CODE", "Python, R, Ruby, JavaScript, Rust, bash, awk"))
L.append(field("EDITOR", f"vi {DIM}(stock){R0}"))
L.append(field("READING", "19th-century existentialists, arXiv papers"))
L.append("")
L.append(f"  {OR}▸{R0} Sells electrons for a living. Moves semicolons for fun.")
L.append("")
L.append(stripes(phase=2))
L.append(pad(f"{DIM}  jusc-edri.sys{R0}", W - 29) + f"{DIM}berlin streets // ev // eof{R0}")

md = "```ansi\n" + "\n".join(L) + "\n```\n"
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "README.md"), "w", encoding="utf-8").write(md)
print("max visible width:", max(vis(l) for l in L))
