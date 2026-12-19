#!/bin/bash
# PR case of cp2k/cp2k#7106 (diamond 6x6x6, analytic d_lP, 16 time points, 8 MPI x 1 OMP) on the login node: master, pr, master, pr.
D=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/02_Claude/0094_pr7106_gw_parallel_perf
L=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/54_Claude/gw_p43_rpa_rirs_small_cell_full_kp/0000_build_noctua_f2/libint_l7/install
module --force purge; module load DefaultModules toolchain foss/2025b
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for rep in 1; do for CODE in master pr; do W=$D/diamond_pr_case/${CODE}_$rep; mkdir -p $W; cd $W; cp ../input.inp .
 CP2K_DATA_DIR=$D/$CODE/source/data LD_LIBRARY_PATH=$D/$CODE/runtime:$L/lib:$LD_LIBRARY_PATH nice -n 10 mpirun -np 8 --bind-to none $D/$CODE/runtime/cp2k.psmp -i input.inp -o output.out > stdout 2> stderr
 echo "$CODE $rep exit $? $(date +%T)"; done; done
