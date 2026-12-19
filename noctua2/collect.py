"""Collect the timers (maximum over ranks, s) and G0W0 gaps of all runs into results.json and results.csv."""
import glob, json, re, os
D = "/scratch/hpc-prf-dyncrys/eprop2d1_Jan/02_Claude/0094_pr7106_gw_parallel_perf"
TIMERS = ["CP2K", "qs_energies", "qs_energies_properties", "prepare_ri_rs", "bloch_orbitals_on_grid",
          "gamma_point_correction", "compute_chi", "compute_W0", "compute_Sigma_x", "compute_Sigma_x_from_V",
          "compute_Sigma_c_from_W_PQ", "compute_Sigma_c_and_QP", "run_gw"]
rows = []
for out in sorted(glob.glob(f"{D}/cases/*/*n/*/output.out")) + sorted(glob.glob(f"{D}/otus/cases/*/*n/*/output.out")):
    case, nodes, code = out.split("/")[-4:-1]
    txt = open(out, errors="replace").read()
    r = {"case": case, "nodes": int(nodes[:-1]), "code": code, "cluster": "otus" if "/otus/" in out else "noctua"}
    i = txt.rfind("T I M I N G")
    for t in TIMERS:
        m = re.search(rf"^ {t} +\d+ +[\d.]+ +[\d.]+ +[\d.]+ +[\d.]+ +([\d.]+)$", txt[i:], re.M) if i > 0 else None
        r[t] = float(m.group(1)) if m else None
    g = re.findall(r"G0W0(?:\+SOC)? indirect band gap \(eV\): +([-\d.]+)", txt)
    r["gap"] = float(g[-1]) if g else None
    r["status"] = "done" if r["CP2K"] else ("abort" if "ABORT" in txt else "running")
    rows.append(r)
json.dump(rows, open(f"{D}/results.json", "w"), indent=1)
with open(f"{D}/results.csv", "w") as f:
    f.write(",".join(["case", "nodes", "code", "cluster", "status", "gap"] + TIMERS) + "\n")
    for r in rows:
        f.write(",".join(str(r[k]) for k in ["case", "nodes", "code", "cluster", "status", "gap"] + TIMERS) + "\n")
print(open(f"{D}/results.csv").read())
