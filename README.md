# CP2K pull request 7106: RI-RS G0W0 timings, current CP2K master vs. this pull request

Inputs, outputs, job scripts and timings of the G0W0@PBE benchmark for
[cp2k/cp2k#7106](https://github.com/cp2k/cp2k/pull/7106) ("RI-RS GW: Improve load balancing and reduce MPI
communication").

- **current CP2K master**: commit `f7a13fcd67` (the base of the pull request), folder name `master`.
- **pull request**: head `a9d39bfb9e`, folder name `pr`.
- Both codes ran one after the other in the same Slurm job on the same nodes (`run.sbatch`), except where a
  run folder says otherwise.

## Machines and run setup

- **Noctua 2** (PC2 Paderborn), partition `normal`: 2x AMD EPYC 7763, 128 cores and 256 GB per node;
  16 MPI ranks x 8 OpenMP threads per node, `OMP_PROC_BIND=close`, `OMP_PLACES=cores`; foss/2025b, GCC 14.3,
  Release build (`noctua2/build.sh`). Runs `1n_128x1`: 128 MPI ranks x 1 thread (about 2 GB per rank).
- **Otus** (PC2 Paderborn): 192 cores per node; 24 MPI ranks x 8 OpenMP threads per node
  (`otus/build_otus.sh`, `otus/run_otus.sbatch`).

## Table of all test cases

Times are the CP2K timers, maximum over the MPI ranks: total time (`CP2K`) and GW time (`run_gw`).
Gap: G0W0 indirect band gap. "–": the run did not finish (see the run folder name and its `output.out`).

| Cluster | Case | Run | Total time (s), master / PR | GW time (s), master / PR | G0W0 gap (eV), master / PR |
|---|---|---|---|---|---|
| noctua2 | `AlN_aug-TZ2` | 1n | 5269 / 5277 | 4941 / 4948 | 5.858 / 5.858 |
| noctua2 | `AlN_aug-TZ2` | 4n | 2018 / 1977 | 1647 / 1617 | 5.858 / 5.858 |
| noctua2 | `C_diamond_DZVP_k6` | 1n_128x1 | 31 / 30 | 24 / 24 | 6.713 / 6.713 |
| noctua2 | `C_diamond_k6_analytic_dlP_too_slow_54_of_17341_blocks_in_77min` | 1n | – / – | – / – | – / – |
| noctua2 | `C_diamond_k6_analytic_dlP_too_slow_54_of_17341_blocks_in_77min` | 4n | – / – | – / – | – / – |
| noctua2 | `C_diamond_k6_aug-TZ2_dlP_9h_cancelled` | 1n | – / – | – / – | – / – |
| noctua2 | `C_diamond_k6_aug-TZ2_dlP_9h_cancelled` | 4n | – / – | – / – | – / – |
| noctua2 | `CdS_wurtzite_GTH_q20_q6_aug-TZ2` | 1n | 4537 / 4436 | 4508 / 4399 | 2.172 / 2.172 |
| noctua2 | `CdS_wurtzite_GTH_q20_q6_aug-TZ2` | 1n_restart_eps_scf_1e-7_stuck | – / – | – / – | – / – |
| noctua2 | `CdS_wurtzite_GTH_q20_q6_aug-TZ2` | 4n | 1389 / 1378 | 1361 / 1354 | 2.172 / 2.172 |
| noctua2 | `CdS_wurtzite_GTH_q20_q6_aug-TZ2` | 4n_scf_from_scratch_pr_not_converged | 1786 / – | 1365 / – | 2.172 / – |
| noctua2 | `Si_aug-TZ2` | 1n | 976 / 976 | 764 / 764 | 1.154 / 1.154 |
| noctua2 | `Si_aug-TZ2` | 1n_128x1 | 6390 / – | 5887 / – | 1.154 / – |
| noctua2 | `Si_aug-TZ2` | 4n | 619 / 635 | 380 / 378 | 1.154 / 1.154 |
| noctua2 | `TiO2_anatase_aug-SZ2` | 1n | 3838 / 3840 | 3687 / 3689 | 3.085 / 3.085 |
| noctua2 | `TiO2_anatase_aug-SZ2` | 4n | 1483 / 1480 | 1279 / 1272 | 3.085 / 3.085 |
| noctua2 | `TiO2_rutile_aug-TZ2` | 2n | 5993 / 5983 | 5460 / 5450 | 3.406 / 3.406 |
| noctua2 | `TiO2_rutile_aug-TZ2` | 4n | 3820 / 3808 | 3311 / 3305 | 3.406 / 3.406 |
| noctua2 | `WSe2_monolayer_aug-TZ2` | 1n | 557 / 558 | 506 / 507 | 1.963 / 1.963 |
| noctua2 | `WSe2_monolayer_aug-TZ2` | 4n | 338 / 334 | 271 / 269 | 1.963 / 1.963 |
| noctua2 | `ZrO2_monoclinic_aug-SZ2` | 1n | 2881 / 2863 | 2747 / 2729 | 5.062 / 5.062 |
| noctua2 | `ZrO2_monoclinic_aug-SZ2` | 4n | 1003 / 988 | 872 / 868 | 5.062 / 5.062 |
| otus | `TiO2_anatase_aug-TZ2` | 4n | 4428 / 4578 | 3319 / 3319 | 3.742 / 3.742 |
| otus | `TiO2_anatase_aug-TZ2` | 8n | 3885 / 3847 | 2582 / 2528 | 3.743 / 3.743 |

`make_table.py` makes this table and `results_all.csv` from the `output.out` files. Peak memory per job step
(Slurm MaxRSS) is in `noctua2/sacct_jobs.txt` and `otus/sacct_jobs.txt`.

Notes on single runs:
- `CdS_wurtzite_GTH_q20_q6_aug-TZ2`: the SCF from scratch with the pull request did not converge in 500 steps
  (master: 286 steps, `4n_scf_from_scratch_pr_not_converged`); the runs `1n` and `4n` start from the converged
  SCF of master.
- `C_diamond_k6_*`: diamond, 6x6x6 k-points, the example of the pull request text. With aug-TZVP-MOLOPT-GTH
  tier 2 and analytic d_lP the d_lP step did not finish (folder names); `C_diamond_DZVP_k6` and
  `noctua2/diamond_pr_case` (8 MPI ranks x 1 thread, login node) are the small versions.
- `Si_aug-TZ2/1n_128x1/pr_time_limit_3h_cancelled`: stopped at the 3 h time limit of the job.

## Comparison with earlier pull requests (same input, same node count)

Earlier timings of the same inputs on the same number of Noctua 2 nodes (16 MPI ranks x 8 threads per node):

| Case | Nodes | Earlier run | Earlier total time (s) | Total time (s), master / PR 7106 |
|---|---|---|---|---|
| `AlN_aug-TZ2` | 1 | [cp2k/cp2k#6715](https://github.com/cp2k/cp2k/pull/6715), 30 Nov 2026, master / PR ([inputs, outputs](https://github.com/JWilhelm/CP2K_PR6715_RIRS_folding_tests)) | 4991 / 5034 | 5269 / 5277 |
| `ZrO2_monoclinic_aug-SZ2` | 1 | cp2k/cp2k#6715, 30 Nov 2026, master / PR | 3573 / 3160 | 2881 / 2863 |
| `Si_aug-TZ2` | 1 | [CPU benchmark](https://github.com/JWilhelm/CP2K_CPU_benchmarks_Noctua2), 27 Nov 2026 | 857 | 976 / 976 |
| `WSe2_monolayer_aug-TZ2` | 1 | CPU benchmark, 27 Nov 2026 | 840 | 557 / 558 |
| `CdS_wurtzite_GTH_q20_q6_aug-TZ2` | 1 | [cp2k/cp2k#6703](https://github.com/cp2k/cp2k/pull/6703), 28 Nov 2026, PR | 7794 | 4537 / 4436 |
| `TiO2_rutile_aug-TZ2` | 2 | cp2k/cp2k#6703, 28 Nov 2026, PR | 5740 | 5993 / 5983 |

The inputs are the same as in the earlier runs; only `&AUTO_RI` moved from `&GW` into `&GW%RI_RS`
(`input.orig_auto_ri_in_gw` is the earlier form), and the WSe₂ input no longer sets `RSKP_TRANSFORM FFT`.

Runs with the inputs of the TiO₂ anatase tests of cp2k/cp2k#6635 (aug-TZVP-MOLOPT-GTH tier 2, 8 nodes) and
cp2k/cp2k#6708 (aug-SZV-MOLOPT-GTH tier 2, 3 nodes) are in `noctua2/cases/TiO2_anatase_aug-TZ2_input_pr6635` and
`noctua2/cases/TiO2_anatase_aug-SZ2_input_pr6708` (`noctua2/run_codes.sbatch`).

## Not in this repository

SCF restart files (`*-RESTART.kp`, 0.2-1.2 GB each), band structure files (`bandstructure_*`), the CP2K source
trees and binaries.

## Timings over the pull requests of Nov/Dec 2026

`timing_history/gw_timing_history.pdf` (script `timing_history/plot_gw_timing_history.py`) shows the wall times of
the table above over the date of the run. Panels (a) and (b) will get the 19 Dec runs with the inputs of
cp2k/cp2k#6635 and cp2k/cp2k#6708 when they have finished; until then panel (a) shows the GW part of the Otus run.
