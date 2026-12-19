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
| noctua2 | `TiO2_anatase_aug-SZ2_input_pr6708` | 3n | 399 / 399 | 378 / 379 | 3.095 / 3.095 |
| noctua2 | `TiO2_anatase_aug-TZ2_input_pr6635` | 8n | – / – | – / – | – / – |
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

TiO₂ anatase with the inputs of the earlier anatase tests, run on 19 Dec 2026:

| Case | Nodes | Earlier run | Earlier total time (s) | Total time (s), master / PR 7106 |
|---|---|---|---|---|
| `TiO2_anatase_aug-SZ2_input_pr6708` | 3 | [cp2k/cp2k#6708](https://github.com/cp2k/cp2k/pull/6708), 29 Nov 2026, master / PR | 446 / 440 | 399 / 399 |
| `TiO2_anatase_aug-TZ2_input_pr6635` | 8 | [cp2k/cp2k#6635](https://github.com/cp2k/cp2k/pull/6635), 22 Nov 2026, PR | 4601 | – / – |

`TiO2_anatase_aug-TZ2_input_pr6635` on 8 Noctua 2 nodes of the partition `normal` (256 GB per node) ran out of memory
in both codes right after χ(iτ) (Slurm state `OUT_OF_MEMORY`, 15.8 GB per MPI rank, CP2K warns "the step after
χ(iτ) may exceed the available memory"); all `largemem` nodes of Noctua 2 are in maintenance until 20 Jan 2027. The
same input on 8 Otus nodes is in the table of all test cases (`otus`, `TiO2_anatase_aug-TZ2`, `8n`).

## Not in this repository

SCF restart files (`*-RESTART.kp`, 0.2-1.2 GB each), band structure files (`bandstructure_*`), the CP2K source
trees and binaries.

## Timings over the pull requests of Nov/Dec 2026

`timing_history/gw_timing_history.pdf` (script `timing_history/plot_gw_timing_history.py`) shows the wall times of
the tables above over the date of the run. Panel (a) shows the GW part of the Otus run for this pull request
(see above for the Noctua 2 run).

## Where the Si run became slower (27 Nov → 18 Dec 2026)

Si, aug-TZVP-MOLOPT-GTH tier 2, one Noctua 2 node, built from CP2K commits between 27 Nov and 18 Dec and all run on
19 Dec 2026 with the input of 27 Nov (`noctua2/cases/Si_aug-TZ2_input_before_pr6992`, `&AUTO_RI` in `&GW`; script
`noctua2/run_builds.sbatch`, builds with `noctua2/build_commits.sh`). Times are CP2K timers, maximum over MPI ranks.

| Case | Build (commit) | Total time (s) | d_lP integration (s) | W0 (s) | Sigma_c (s) | RI functions | G0W0 gap (eV) |
|---|---|---|---|---|---|---|---|
| `Si_aug-TZ2` | master_f7a13fc_libxsmm_build | 971 | 262 | 60 | 105 | 324 | 1.155 |
| `Si_aug-TZ2` | master_f7a13fc_pr7106_build | 973 | 262 | 64 | 105 | 330 | 1.154 |
| `Si_aug-TZ2_input_before_pr6992` | 3dec_3d5d2e53f7 | 882 | 205 | 53 | 84 | 304 | 1.150 |
| `Si_aug-TZ2_input_before_pr6992` | before_6759_06173216cf | 891 | 204 | 53 | 100 | 304 | 1.143 |
| `Si_aug-TZ2_input_before_pr6992` | before_6775_8c076d70b8 | 892 | 203 | 53 | 100 | 304 | 1.143 |
| `Si_aug-TZ2_input_before_pr6992` | before_6868_69028383f9 | 982 | 258 | 74 | 101 | 324 | 1.152 |
| `Si_aug-TZ2_input_before_pr6992` | old_build_27nov_300c0a4 | 868 | 197 | 54 | 85 | 304 | 1.151 |
| `Si_aug-TZ2_input_before_pr6992` | with_6759_fe4770ad80 | 894 | 205 | 53 | 100 | 304 | 1.143 |
| `Si_aug-TZ2_input_before_pr6992` | with_6775_9869f1c745 | 980 | 255 | 73 | 101 | 324 | 1.149 |
| `Si_aug-TZ2_input_before_pr6992` | with_6868_8461c4843f | 984 | 257 | 74 | 102 | 324 | 1.152 |

- [cp2k/cp2k#6775](https://github.com/cp2k/cp2k/pull/6775) ("AUTO_RI: larger reference RI basis so that
  RI_AO_RATIO is reached") raises the number of automatic RI functions from 304 to 324 (the requested 3.0 per AO
  function) and the total time from 892 s to 980 s: the d_lP grid integration takes 52 s and W0 20 s longer.
- Between 3 Dec and 4 Dec the Σ^c step takes 16 s longer and the gap changes by 7 meV; in this range
  [cp2k/cp2k#6734](https://github.com/cp2k/cp2k/pull/6734) ("wider Σ^c fit and wide root check for the Nevanlinna
  continuation") is the only change of the analytic continuation. This commit was not run on its own.
- Two builds of the current master (the build of this pull request and one with LIBXSMM and Spack libint, folder
  `master_f7a13fc_libxsmm_build`) give the same time; the build options are not the cause. The 27 Nov binary gives
  868 s on 19 Dec against 857 s on 27 Nov, so the Noctua 2 nodes after the maintenance are not the cause.

`timing_history/si_slowdown_by_commit.pdf` shows the five steps as bars. Report (PDF): `report/gw_timing_report_20261219.pdf`.
