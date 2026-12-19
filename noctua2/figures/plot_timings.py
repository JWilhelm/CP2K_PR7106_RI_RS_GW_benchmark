"""Figures for the benchmarks of cp2k/cp2k#7106: GW timers of the current master and of the PR."""
import csv
import re
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator

plt.rcParams.update({"font.family": "serif", "font.size": 9, "mathtext.fontset": "stix"})
GRID = dict(color="0.85", linewidth=0.5)
LEGEND = dict(frameon=True, fancybox=False, edgecolor="black", facecolor="white", framealpha=1)

LABELS = {
    "Si_aug-TZ2": r"Si",
    "C_diamond_k6": r"C (diamond, $6\times6\times6$)",
    "WSe2_monolayer_aug-TZ2": r"WSe$_2$ monolayer",
    "AlN_aug-TZ2": r"AlN",
    "CdS_wurtzite_GTH_q20_q6_aug-TZ2": r"CdS",
    "ZrO2_monoclinic_aug-SZ2": r"ZrO$_2$ ($9\times9\times9$)",
    "TiO2_anatase_aug-SZ2": r"TiO$_2$ anatase, aug-SZ2",
    "TiO2_rutile_aug-TZ2": r"TiO$_2$ rutile",
    "TiO2_anatase_aug-TZ2": r"TiO$_2$ anatase, aug-TZ2 (Otus)",
}
TIMERS = [("run_gw", "GW total"), ("compute_chi", r"$\chi$"), ("compute_Sigma_c_from_W_PQ", r"$\Sigma^\mathrm{c}$ from $W$")]


def read_rows(csv_file, otus_files):
    rows = {}
    for r in csv.DictReader(open(csv_file)):
        if r["status"] == "done":
            rows[(r["case"], int(r["nodes"]), r["code"])] = r
    for f in otus_files:
        nodes = int(re.search(r"_(\d+)n\.txt", f).group(1))
        code = None
        for line in open(f):
            if line.startswith("=="):
                code = line.split()[1]
                rows[("TiO2_anatase_aug-TZ2", nodes, code)] = {}
            elif line.split()[0] in dict(TIMERS) or line.split()[0] == "CP2K":
                rows[("TiO2_anatase_aug-TZ2", nodes, code)][line.split()[0]] = line.split()[-1]
    return rows


def speedup_figure(rows, out):
    keys = sorted({(c, n) for c, n, code in rows if (c, n, "pr") in rows and (c, n, "master") in rows},
                  key=lambda k: (list(LABELS).index(k[0]), k[1]))
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 0.22 * len(keys) + 1.2), sharey=True)
    names = [f"{LABELS[c]}, {n} node{'s' if n > 1 else ''}" for c, n in keys]
    for ax, (timer, title), letter in zip(axes, TIMERS, "abc"):
        gain = []
        for c, n in keys:
            m, p = rows[(c, n, "master")].get(timer), rows[(c, n, "pr")].get(timer)
            gain.append(100.0 * (float(m) - float(p)) / float(m) if m not in (None, "None") and p not in (None, "None") else 0.0)
        ax.barh(range(len(keys)), gain, color="tab:blue", zorder=2)
        ax.set_axisbelow(True)
        ax.xaxis.grid(True, **GRID)
        ax.xaxis.set_major_locator(MultipleLocator(10))
        ax.xaxis.set_minor_locator(MultipleLocator(5))
        ax.set_xlim(-10, 30)
        ax.axvline(0, color="black", linewidth=0.6)
        ax.set_title(title)
        ax.text(0.03, 0.98, f"({letter})", transform=ax.transAxes, va="top", ha="left", fontweight="bold",
                bbox=dict(facecolor="white", edgecolor="none", pad=1))
    axes[0].set_yticks(range(len(keys)))
    axes[0].set_yticklabels(names)
    axes[0].invert_yaxis()
    fig.supxlabel("time saved by the PR relative to the current master (%)", fontsize=9)
    fig.tight_layout()
    fig.savefig(out)


def scaling_figure(rows, out):
    fig, ax = plt.subplots(figsize=(7.0, 3.0))
    for i, case in enumerate(LABELS):
        for code, style in (("master", "-"), ("pr", "--")):
            pts = sorted((n, float(r["run_gw"])) for (c, n, cd), r in rows.items() if c == case and cd == code and r.get("run_gw"))
            if len(pts) < 2:
                continue
            ax.plot([n for n, t in pts], [t / 60.0 for n, t in pts], style, marker="o", markersize=3, color=f"C{i}",
                    label=LABELS[case] if code == "master" else None, zorder=2)
    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.set_xticks([1, 2, 4, 8])
    ax.set_xticklabels(["1", "2", "4", "8"])
    ax.set_yticks([5, 10, 20, 50, 100])
    ax.set_yticklabels(["5", "10", "20", "50", "100"])
    ax.minorticks_off()
    ax.set_axisbelow(True)
    ax.grid(True, **GRID)
    ax.set_xlabel("nodes")
    ax.set_ylabel("GW time (min)")
    ax.plot([], [], "k-", label="current master")
    ax.plot([], [], "k--", label="PR")
    ax.legend(fontsize=7, loc="upper left", bbox_to_anchor=(1.02, 1.0), **LEGEND)
    fig.tight_layout()
    fig.savefig(out)


if __name__ == "__main__":
    data = read_rows(sys.argv[1], sys.argv[2:])
    speedup_figure(data, "fig_time_saved_by_pr.pdf")
    scaling_figure(data, "fig_gw_time_vs_nodes.pdf")
