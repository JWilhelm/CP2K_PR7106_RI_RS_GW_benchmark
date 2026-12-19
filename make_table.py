"""Collect total time, GW time (timer run_gw, maximum over MPI ranks) and G0W0 indirect gap of every run in
noctua2/cases and otus/cases into results_all.csv and print the Markdown table of all test cases."""
import glob, re

TIMERS = ["CP2K", "prepare_ri_rs", "integrate_potentials", "compute_chi", "compute_W0", "compute_Sigma_x",
          "compute_Sigma_c_and_QP", "run_gw"]
rows = []
for out in sorted(glob.glob("*/cases/*/*/*/output.out")):
    cluster, _, case, run, code = out.split("/")[:5]
    txt = open(out, errors="replace").read()
    i = txt.rfind("T I M I N G")
    r = {"cluster": cluster, "case": case, "run": run, "code": code}
    for t in TIMERS:
        m = re.search(rf"^ {t} +\d+ +[\d.]+ +[\d.]+ +[\d.]+ +[\d.]+ +([\d.]+)$", txt[i:], re.M) if i > 0 else None
        r[t] = float(m.group(1)) if m else None
    n = re.findall(r"automatic RI functions for .*: +(\d+)", txt)
    r["n_RI"] = n[-1] if n else None
    g = re.findall(r"G0W0(?:\+SOC)? indirect band gap \(eV\): +([-\d.]+)", txt)
    r["gap"] = g[-1] if g else None
    rows.append(r)

with open("results_all.csv", "w") as f:
    keys = ["cluster", "case", "run", "code", "gap", "n_RI"] + TIMERS
    f.write(",".join(keys) + "\n")
    for r in rows:
        f.write(",".join("" if r[k] is None else str(r[k]) for k in keys) + "\n")

fmt = lambda x: "–" if x is None else f"{x:.0f}"
pairs = {}
for r in rows:
    pairs.setdefault((r["cluster"], r["case"], r["run"]), {})[r["code"]] = r
print("| Cluster | Case | Run | Total time (s), master / PR | GW time (s), master / PR | G0W0 gap (eV), master / PR |")
print("|---|---|---|---|---|---|")
for (cl, case, run), p in sorted(pairs.items()):
    if run.endswith("_builds"):
        continue
    m, q = p.get("master", {}), p.get("pr", {})
    print(f"| {cl} | `{case}` | {run} | {fmt(m.get('CP2K'))} / {fmt(q.get('CP2K'))} | "
          f"{fmt(m.get('run_gw'))} / {fmt(q.get('run_gw'))} | {m.get('gap') or '–'} / {q.get('gap') or '–'} |")

print()
print("| Case | Build (commit) | Total time (s) | d_lP integration (s) | W0 (s) | Sigma_c (s) | RI functions | G0W0 gap (eV) |")
print("|---|---|---|---|---|---|---|---|")
for r in sorted((r for r in rows if r["run"].endswith("_builds")), key=lambda r: (r["case"], r["code"])):
    print(f"| `{r['case']}` | {r['code']} | {fmt(r['CP2K'])} | {fmt(r['integrate_potentials'])} | {fmt(r['compute_W0'])} | "
          f"{fmt(r['compute_Sigma_c_and_QP'])} | {r['n_RI'] or '–'} | {r['gap'] or '–'} |")
