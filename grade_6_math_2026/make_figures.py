"""Draws every figure used by teacher-note.qmd and student-guide.qmd.
Run:  python3 make_figures.py      (needs matplotlib)"""
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc, Polygon

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
INK, BLUE, ORANGE, GREEN, GREY, RED = "#23272e", "#2866a8", "#c8681c", "#2e7d4f", "#8a9099", "#b23a3a"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "svg.hashsalt": "pb"})
S = 0.46  # inches per cm of drawing: same scale everywhere, so text size is consistent

def P(x, y): return np.array([x, y], float)
def canvas(xlim, ylim, s=S):
    fig = plt.figure(figsize=((xlim[1]-xlim[0])*s, (ylim[1]-ylim[0])*s))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    ax.set_aspect("equal"); ax.axis("off"); return fig, ax
def save(fig, name):
    fig.savefig(os.path.join(OUT, name + ".svg"), transparent=True, metadata={"Date": None}); plt.close(fig)
def line(ax, a, b, c=INK, lw=1.8, ls="-", z=2):
    ax.plot([a[0], b[0]], [a[1], b[1]], color=c, lw=lw, ls=ls, zorder=z, solid_capstyle="round")
def dot(ax, p, c=INK, ms=6.5): ax.plot(*p, "o", color=c, ms=ms, zorder=6)
def text(ax, p, t, c=INK, dx=0, dy=0, size=11, bold=False, ha="center", bg=False):
    ax.text(p[0]+dx, p[1]+dy, t, color=c, ha=ha, va="center", fontsize=size, zorder=7,
            fontweight="bold" if bold else "normal",
            bbox=dict(fc="white", ec="none", pad=1) if bg else None)
def ticks(ax, a, b, n=1, c=INK):
    d = (b-a)/np.linalg.norm(b-a); p = np.array([-d[1], d[0]])
    for i in range(n):
        m = (a+b)/2 + d*(i-(n-1)/2)*0.16
        line(ax, m-p*0.18, m+p*0.18, c, 1.5, z=4)
def right_angle(ax, o, u, v, s=0.35, c=INK):
    u = u/np.linalg.norm(u)*s; v = v/np.linalg.norm(v)*s
    ax.plot(*np.array([o+u, o+u+v, o+v]).T, color=c, lw=1.2, zorder=4)
def circle(ax, c, r, col, ls="-", lw=1.3):
    ax.add_patch(Circle(c, r, fill=False, ec=col, lw=lw, ls=ls, zorder=1))
def arc(ax, c, r, target, col, half=13, lw=1.7):
    a = np.degrees(np.arctan2(*(target-c)[::-1]))
    ax.add_patch(Arc(c, 2*r, 2*r, theta1=a-half, theta2=a+half, color=col, lw=lw, zorder=3))
def segment(ax, A, B, labels=("A", "B")):
    line(ax, A, B); dot(ax, A); dot(ax, B)
    text(ax, A, labels[0], dx=-0.4, dy=-0.05, bold=True); text(ax, B, labels[1], dx=0.4, dy=-0.05, bold=True)
def person(ax, p, col, name):
    x, y = p
    ax.add_patch(Circle((x, y+1.15), 0.24, fc=col, ec=col, zorder=5))
    for a, b in [((x, y+0.9), (x, y+0.35)), ((x, y+0.35), (x-0.27, y)), ((x, y+0.35), (x+0.27, y)),
                 ((x-0.35, y+0.6), (x, y+0.8)), ((x, y+0.8), (x+0.35, y+0.6))]:
        line(ax, P(*a), P(*b), col, 2.2, z=5)
    text(ax, p, name, col, dy=-0.45, bold=True)

A, B, M = P(-4, 0), P(4, 0), P(0, 0)

# 1 two friends and you
f, ax = canvas((-5.5, 5.5), (-1.4, 2.2))
line(ax, A, B, GREY, 1.2, "--")
person(ax, A, BLUE, "Asha (A)"); person(ax, B, ORANGE, "Bala (B)"); person(ax, M, GREEN, "You")
text(ax, P(-2, 0), "4 m", GREY, dy=0.35); text(ax, P(2, 0), "4 m", GREY, dy=0.35)
save(f, "friends")

# 2 many spots
f, ax = canvas((-5.5, 5.5), (-4.2, 4.2))
segment(ax, A, B)
for y in (3, -3):
    q = P(0, y); d = np.hypot(4, y)
    for E, c in ((A, BLUE), (B, ORANGE)):
        line(ax, E, q, c, 1.2, "--"); text(ax, (E+q)/2, f"{d:.0f} m", c, bg=True)
for y in (-3, -1.5, 0, 1.5, 3): dot(ax, P(0, y), GREEN, 8)
text(ax, P(0, 3), "also equal!", GREEN, dy=0.6)
save(f, "many-spots")

# 3 wrong direction
f, ax = canvas((-5.5, 5.5), (-1.0, 4.6))
segment(ax, A, B)
line(ax, M, P(0, 4), GREEN, 1.6, "--")
for q, lab in ((P(2, 3.5), "you drift\ntowards B"),):
    line(ax, M, q, RED, 2); dot(ax, q, RED)
    for E, c in ((A, BLUE), (B, ORANGE)):
        line(ax, E, q, c, 1.2, "--"); text(ax, (E+q)/2, f"{np.linalg.norm(q-E):.1f} m", c, bg=True)
    text(ax, q, lab, RED, dy=0.65)
text(ax, P(0, 4), "go this way", GREEN, dx=-1.4)
save(f, "wrong-way")

# 4 small steps
f, ax = canvas((-5.6, 7.4), (-0.9, 4.9))
segment(ax, A, B)
for i, y in enumerate((0, 1, 2, 3, 4)):
    q = P(0, y); d = np.hypot(4, y)
    if y:
        line(ax, A, q, BLUE, 0.8, ":"); line(ax, B, q, ORANGE, 0.8, ":")
        ax.annotate("", xy=q-P(0, .12), xytext=q-P(0, .88), arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.5))
    dot(ax, q, GREEN)
    text(ax, P(4.7, y), f"{d:.1f}  and  {d:.1f}", GREY, ha="left", size=10)
text(ax, P(4.7, 4.65), "to A and to B (m)", GREY, ha="left", size=9)
save(f, "small-steps")

# 5 the perpendicular bisector
def bisector(ax, lo=-3.8, hi=3.8):
    line(ax, P(0, lo), P(0, hi), GREEN, 2.2)
    for y in (lo, hi):
        s = np.sign(y)
        ax.annotate("", xy=(0, y+s*0.35), xytext=(0, y), arrowprops=dict(arrowstyle="->", color=GREEN, lw=2))
f, ax = canvas((-5.5, 5.5), (-4.4, 4.4))
segment(ax, A, B); bisector(ax); dot(ax, M)
ticks(ax, A, M); ticks(ax, M, B); right_angle(ax, M, P(1, 0), P(0, 1))
text(ax, M, "M", dx=-0.4, dy=-0.4, bold=True)
text(ax, P(0, 3), "perpendicular\nbisector of AB", GREEN, dx=2.0)
save(f, "named")

# 7 what is a circle
f, ax = canvas((-4, 4), (-3.6, 3.6))
circle(ax, M, 3, INK, lw=1.8); dot(ax, M); text(ax, M, "centre O", dy=-0.55, bg=True)
for i, a in enumerate((20, 80, 150, 230, 310)):
    q = 3*P(np.cos(np.radians(a)), np.sin(np.radians(a)))
    line(ax, M, q, BLUE, 1.3); dot(ax, q, BLUE); text(ax, q*0.55, "3 cm", BLUE, bg=True, size=9.5)
save(f, "circle")

# 8 one circle round A
f, ax = canvas((-9.6, 5.6), (-5.6, 5.6), 0.36)
segment(ax, A, B); circle(ax, A, 5, BLUE, lw=1.8)
for a in (35, 95, 160, 225, 300):
    q = A + 5*P(np.cos(np.radians(a)), np.sin(np.radians(a))); line(ax, A, q, BLUE, 1, "--"); dot(ax, q, BLUE, 5)
text(ax, A+2.5*P(np.cos(np.radians(95)), np.sin(np.radians(95))), "5 cm", BLUE, bg=True)
save(f, "one-circle")

# 9 two circles
X, Y = P(0, 3), P(0, -3)
f, ax = canvas((-9.8, 9.8), (-5.8, 5.8), 0.33)
segment(ax, A, B); circle(ax, A, 5, BLUE); circle(ax, B, 5, ORANGE)
for q, n, dy in ((X, "X", 0.75), (Y, "Y", -0.75)):
    line(ax, A, q, BLUE, 1.4, "--"); line(ax, B, q, ORANGE, 1.4, "--"); dot(ax, q, GREEN, 8); text(ax, q, n, GREEN, dy=dy, bold=True)
    text(ax, (A+q)/2, "5", BLUE, bg=True); text(ax, (B+q)/2, "5", ORANGE, bg=True)
save(f, "two-circles")

# 10 too small, exactly half
f, ax = canvas((-8, 8), (-3.8, 3.8), 0.38)
segment(ax, A, B); circle(ax, A, 3, BLUE); circle(ax, B, 3, ORANGE)
text(ax, M, "gap: nothing\nin common", RED, dy=3.3)
line(ax, A, A+P(0, 3), BLUE, 1, "--"); line(ax, B, B+P(0, 3), ORANGE, 1, "--")
text(ax, A+P(0, 1.5), "3", BLUE, bg=True); text(ax, B+P(0, 1.5), "3", ORANGE, bg=True)
save(f, "radius-small")
f, ax = canvas((-9, 9), (-4.8, 4.8), 0.34)
segment(ax, A, B); circle(ax, A, 4, BLUE); circle(ax, B, 4, ORANGE); dot(ax, M, GREEN, 8)
text(ax, M, "only one\ncommon point", GREEN, dy=4.1)
save(f, "radius-half")

# 11 joining
f, ax = canvas((-9.8, 9.8), (-5.8, 5.8), 0.33)
segment(ax, A, B); circle(ax, A, 5, BLUE, lw=0.9); circle(ax, B, 5, ORANGE, lw=0.9); bisector(ax, -5, 5)
for q, n in ((X, "X"), (Y, "Y")): dot(ax, q, GREEN, 8); text(ax, q, n, GREEN, dx=0.65, bold=True)
right_angle(ax, M, P(1, 0), P(0, 1), 0.5); ticks(ax, A, M); ticks(ax, M, B)
save(f, "joined")

# 12-15 construction, step by step
def base(ylim=(-4.6, 4.6)):
    f, ax = canvas((-5.4, 5.4), ylim); segment(ax, A, B); return f, ax
f, ax = base(); text(ax, M, "8 cm", GREY, dy=0.45); save(f, "step1")
f, ax = base()
for q in (X, Y): arc(ax, A, 5, q, BLUE)
line(ax, A, X, BLUE, 1, "--"); text(ax, (A+X)/2, "5 cm", BLUE, bg=True); save(f, "step2")
f, ax = base()
for q, n in ((X, "X"), (Y, "Y")):
    arc(ax, A, 5, q, BLUE); arc(ax, B, 5, q, ORANGE); text(ax, q, n, GREEN, dx=0.8, bold=True)
line(ax, B, X, ORANGE, 1, "--"); text(ax, (B+X)/2, "5 cm", ORANGE, bg=True); save(f, "step3")
f, ax = base()
for q, n in ((X, "X"), (Y, "Y")):
    arc(ax, A, 5, q, BLUE); arc(ax, B, 5, q, ORANGE); dot(ax, q, GREEN); text(ax, q, n, GREEN, dx=0.8, bold=True)
line(ax, P(0, -4.3), P(0, 4.3), GREEN, 2.2); right_angle(ax, M, P(1, 0), P(0, 1)); ticks(ax, A, M); ticks(ax, M, B)
text(ax, M, "M", dx=-0.4, dy=-0.4, bold=True); save(f, "step4")

# 16 same side
X2 = P(0, np.sqrt(7**2-16))
f, ax = canvas((-5.5, 5.5), (-1.4, 6.6))
segment(ax, A, B)
for q, r, n in ((X, 5, "X"), (X2, 7, "Z")):
    arc(ax, A, r, q, BLUE); arc(ax, B, r, q, ORANGE); dot(ax, q, GREEN)
    text(ax, q, f"{n}  (radius {r} cm)", GREEN, dx=2.3)
line(ax, P(0, -1.2), P(0, 6.4), GREEN, 2.2); right_angle(ax, M, P(1, 0), P(0, 1))
save(f, "same-side")

# 17 many radii
f, ax = canvas((-9, 9), (-6.2, 6.2), 0.34)
for r in (4.5, 5, 5.8, 6.8, 7.8):
    h = np.sqrt(r*r-16)
    for q in (P(0, h), P(0, -h)):
        if abs(q[1]) < 6:
            arc(ax, A, r, q, BLUE, 8, 1.1); arc(ax, B, r, q, ORANGE, 8, 1.1); dot(ax, q, GREEN, 6)
segment(ax, A, B); save(f, "many-radii")

# 18 folding
f, ax = canvas((-6, 6), (-3.4, 3.8))
ax.add_patch(Polygon([(-5.3, -2.6), (5.3, -2.6), (5.3, 2.6), (-5.3, 2.6)], fc="#f6f1e4", ec=GREY))
segment(ax, A, B); line(ax, P(0, -2.6), P(0, 2.6), GREEN, 1.8, "--")
ax.annotate("", xy=(-2.6, 0.7), xytext=(2.6, 0.7), arrowprops=dict(arrowstyle="->", color=RED, lw=1.8, connectionstyle="arc3,rad=0.55"))
text(ax, P(0, 3.25), "fold so that B lands exactly on A", RED)
text(ax, P(0, -3.05), "the crease", GREEN)
save(f, "fold")

# 19 triangle 3, 5, 7
C0, C1 = P(0, 0), P(3, 0)
x = (25-49+9)/6; T = P(x, np.sqrt(25-x*x))
f, ax = canvas((-6.2, 11), (-1.2, 6.6), 0.42)
segment(ax, C0, C1, ("P", "Q")); arc(ax, C0, 5, T, BLUE, 30); arc(ax, C1, 7, T, ORANGE, 24)
line(ax, C0, T, BLUE); line(ax, C1, T, ORANGE); dot(ax, T, GREEN, 8)
text(ax, T, "R", GREEN, dy=0.6, bold=True); text(ax, (C0+T)/2, "5 cm", BLUE, bg=True)
text(ax, (C1+T)/2, "7 cm", ORANGE, bg=True); text(ax, (C0+C1)/2, "3 cm", dy=-0.5)
save(f, "triangle")
f, ax = canvas((-4, 13.6), (-4.8, 4.8), 0.36)
a, b = P(0, 0), P(9, 0); segment(ax, a, b, ("P", "Q")); circle(ax, a, 3, BLUE); circle(ax, b, 4, ORANGE)
text(ax, P(3.6, 0), "9 cm", dy=-0.5); text(ax, P(4, 0), "they never meet", RED, dy=4.2)
line(ax, a, a+P(0, 3), BLUE, 1, "--"); text(ax, P(0, 1.5), "3", BLUE, bg=True)
line(ax, b, b+P(0, 4), ORANGE, 1, "--"); text(ax, P(9, 2), "4", ORANGE, bg=True)
save(f, "no-triangle")

# 20 parallel line by walking
f, ax = canvas((-6, 6.6), (-1.0, 3.6))
line(ax, P(-5, 0), P(3.5, 0)); d = P(1.6, 2.4)
for x in (-4.5, -2.5, -0.5, 1.5, 3):
    s = P(x, 0); dot(ax, s)
    ax.annotate("", xy=s+d, xytext=s, arrowprops=dict(arrowstyle="->", color=BLUE, lw=1.4)); dot(ax, s+d, GREEN)
line(ax, P(-5, 0)+d, P(3.5, 0)+d, GREEN, 2)
text(ax, P(-4.5, 1.6), "same direction,\nsame distance", BLUE, dx=-0.0, size=10)
save(f, "parallel")

# 21 three houses (exercise)
f, ax = canvas((-5, 5), (-1.2, 4.8))
for p, n in ((P(-3.5, 0), "House 1"), (P(3.5, 0.4), "House 2"), (P(-0.8, 3.6), "House 3")):
    ax.add_patch(Polygon([p+P(-.35, -.3), p+P(.35, -.3), p+P(.35, .2), p+P(0, .55), p+P(-.35, .2)], fc="#f6f1e4", ec=INK))
    text(ax, p, n, dy=-0.65)
save(f, "houses")
print(len(os.listdir(OUT)), "figures")
