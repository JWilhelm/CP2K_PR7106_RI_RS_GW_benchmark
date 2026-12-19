"""Si, aug-TZVP-MOLOPT-GTH tier 2, 12x12x12 k-points, G0W0@PBE on one Noctua 2 node (16 MPI ranks x 8 OpenMP
threads): wall time of the CP2K code at five points between 27 Nov and 18 Dec 2026, all run on 19 Dec 2026 with the
same input. Numbers from results_all.csv of JWilhelm/CP2K_PR7106_RI_RS_GW_benchmark."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

plt.rcParams.update({"font.family": "serif", "font.serif": ["Times New Roman", "Liberation Serif", "DejaVu Serif"],
                     "mathtext.fontset": "stix", "font.size": 8})
# label, total, d_lP integration, W0, Sigma_c, number of RI functions
STAGES = [("27 Nov", 868, 197, 54, 85, 304),
          ("3 Dec", 882, 205, 53, 84, 304),
          ("4 Dec\n+ #6734", 892, 203, 53, 100, 304),
          ("4 Dec\n+ #6775", 980, 255, 73, 101, 324),
          ("18 Dec\ncurrent", 973, 262, 64, 105, 330)]
COLORS = ["#1f77b4", "#ff7f0e", "#2ca02c", "0.75"]
NAMES = ["d$_{lP}$ grid integration", "$W_0$", "$\\Sigma^\\mathrm{c}$ and QP energies", "rest"]

fig, ax = plt.subplots(figsize=(3.4, 2.8), constrained_layout=True)
ax.grid(True, axis="y", which="major", color="0.85", linewidth=0.5)
ax.grid(True, axis="y", which="minor", color="0.93", linewidth=0.4)
ax.set_axisbelow(True)
for i, (lab, tot, dlp, w0, sc, nri) in enumerate(STAGES):
    bottom = 0
    for val, col in zip((dlp, w0, sc, tot - dlp - w0 - sc), COLORS):
        ax.bar(i, val, bottom=bottom, color=col, width=0.6)
        bottom += val
    ax.text(i, tot + 15, f"{tot} s\n{nri} RI", ha="center", va="bottom", fontsize=7)
ax.set_xticks(range(len(STAGES)), [s[0] for s in STAGES], fontsize=7)
ax.set_ylim(0, 1400)
ax.yaxis.set_major_locator(MultipleLocator(200))
ax.yaxis.set_minor_locator(MultipleLocator(50))
ax.set_ylabel("wall time (s)")
ax.legend([plt.Rectangle((0, 0), 1, 1, color=c) for c in COLORS], NAMES, loc="upper left", fontsize=6.5, ncol=2,
          frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1)
fig.savefig("si_slowdown_by_commit.png", dpi=200)
fig.savefig("si_slowdown_by_commit.pdf")
