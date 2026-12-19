"""RI-RS G0W0@PBE wall time per test case over the pull requests of Nov/Dec 2026 (Noctua 2, 16 MPI ranks x 8
OpenMP threads per node, same input and node count within each panel). Earlier numbers from Jan's timing tables in
cp2k/cp2k pull requests and benchmark repositories; 19 Dec numbers from JWilhelm/CP2K_PR7106_RI_RS_GW_benchmark."""
import datetime as dt
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import matplotlib.dates as mdates

plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
                     "mathtext.fontset": "stix", "font.size": 8})
D = lambda m, d: dt.date(2026, m, d)

# per panel: title, node count, master points (date, s), pull request points (date, s, label),
# Otus points (date, s, label) for the GW part only
PANELS = [
    ("TiO$_2$ anatase", "aug-TZVP tier 2, 8 nodes",
     [(D(11, 19), 9078), (D(11, 21), 7374)],
     [(D(11, 19), 7670, "#6591"), (D(11, 21), 6543, "#6626"), (D(11, 22), 4601, "#6635")],
     [(D(12, 19), 2582, None), (D(12, 19), 2528, "#7106")]),
    ("TiO$_2$ anatase", "aug-SZV tier 2, 3 nodes",
     [(D(11, 14), 1041), (D(11, 29), 446.5), (D(12, 19), 399.1)],
     [(D(11, 14), 1042, "#6454"), (D(11, 29), 439.9, "#6708"), (D(12, 19), 398.5, "#7106")], []),
    ("AlN", "aug-TZVP tier 2, 1 node",
     [(D(11, 30), 4991), (D(12, 19), 5269)],
     [(D(11, 30), 5034, "#6715"), (D(12, 19), 5277, "#7106")], []),
    ("ZrO$_2$ monoclinic", "aug-SZV tier 2, 1 node",
     [(D(11, 30), 3573), (D(12, 19), 2881)],
     [(D(11, 30), 3160, "#6715"), (D(12, 19), 2863, "#7106")], []),
    ("Si", "aug-TZVP tier 2, 1 node",
     [(D(11, 27), 857), (D(12, 19), 976)],
     [(D(12, 19), 976, "#7106")], []),
    ("WSe$_2$ monolayer", "aug-TZVP tier 2, 1 node",
     [(D(11, 27), 840), (D(12, 19), 557)],
     [(D(12, 19), 558, "#7106")], []),
    ("CdS wurtzite", "aug-TZVP tier 2, 1 node",
     [(D(12, 19), 4537)],
     [(D(11, 28), 7794, "#6703"), (D(12, 19), 4436, "#7106")], []),
    ("TiO$_2$ rutile", "aug-TZVP tier 2, 2 nodes",
     [(D(12, 19), 5993)],
     [(D(11, 28), 5740, "#6703"), (D(12, 19), 5983, "#7106")], []),
]

# (panel, label) written right of / below the point instead of above, where above it would cover another
# point or label
LABEL_RIGHT_OF_POINT = {(1, "#6454")}
LABEL_BELOW_POINT = {(3, "#6715")}


def tick_step(vmax):
    for step in (100, 200, 500, 1000, 2000, 5000):
        if vmax / step <= 6:
            return step


fig, axs = plt.subplots(2, 4, figsize=(7.0, 4.6), constrained_layout=True, sharex=True)
for k, (ax, (title, nodes, master, pr, otus)) in enumerate(zip(axs.flat, PANELS)):
    ax.grid(True, which="major", color="0.85", linewidth=0.5)
    ax.grid(True, which="minor", color="0.93", linewidth=0.4)
    ax.set_axisbelow(True)
    ax.plot([d for d, _ in master], [t for _, t in master], "-o", color="k", ms=4, lw=1)
    ax.plot([d for d, _, _ in pr], [t for _, t, _ in pr], "s", color="tab:red", ms=4)
    for d, t, lab in pr:
        right = k == 0 or (k, lab) in LABEL_RIGHT_OF_POINT
        below = (k, lab) in LABEL_BELOW_POINT
        ax.annotate(lab, (d, t), xytext=(6, -1) if right else (0, -6 if below else 6), textcoords="offset points",
                    fontsize=7, color="tab:red", ha="left" if right else "center",
                    va="center" if right else ("top" if below else "bottom"))
    for d, t, lab in otus:
        ax.plot(d, t, "s" if lab else "o", mfc="white", mec="tab:red" if lab else "k", ms=6 if lab else 4, zorder=3 if lab else 4)
        if lab:
            ax.annotate(lab + " (Otus)", (d, t), xytext=(0, -9), textcoords="offset points", fontsize=7,
                        color="tab:red", ha="right")
    vmax = max([t for _, t in master] + [t for _, t, _ in pr] + [t for _, t, _ in otus])
    step = tick_step(1.15 * vmax)
    ax.set_ylim(0, step * (int(1.15 * vmax / step) + 1))
    ax.yaxis.set_major_locator(MultipleLocator(step))
    ax.yaxis.set_minor_locator(MultipleLocator(step / 5 if step in (500, 5000) else step / 4))
    ax.set_title(f"{title}\n{nodes}", fontsize=8)
    ax.text(0.04, 0.96, f"({'abcdefgh'[k]})", transform=ax.transAxes, va="top", fontweight="bold")
    ax.xaxis.set_major_locator(mdates.DayLocator(bymonthday=1))
    ax.xaxis.set_minor_locator(mdates.DayLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%-d %b"))
    ax.set_xlim(D(11, 1), dt.date(2027, 1, 1))
    if k % 4 == 0:
        ax.set_ylabel("wall time (s)")
    if k >= 4:
        ax.set_xlabel("date of the run (2026)")
handles = [plt.Line2D([], [], marker="o", color="k", ms=4, lw=1, label="current CP2K master"),
           plt.Line2D([], [], marker="s", color="tab:red", ms=4, lw=0, label="pull request"),
           plt.Line2D([], [], marker="s", mfc="white", mec="tab:red", ms=4, lw=0,
                      label="pull request, Otus, GW part only")]
fig.legend(handles=handles, loc="outside lower center", ncol=3, fontsize=7, frameon=True, fancybox=False,
           edgecolor="black", facecolor="white", framealpha=1)
fig.savefig("gw_timing_history.png", dpi=200)
fig.savefig("gw_timing_history.pdf")
