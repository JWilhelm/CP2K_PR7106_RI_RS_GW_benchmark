#!/bin/bash
# PR 7106 benchmark on Otus: G0W0 input cases/$CASE/input.inp, first with CP2K master f7a13fcd67, then with
# PR head a9d39bfb9e, on the same nodes; output in cases/$CASE/${SLURM_NNODES}n/{master,pr}. 24 ranks x 8 threads per node.
#SBATCH --partition=normal
#SBATCH --ntasks-per-node=24
#SBATCH --cpus-per-task=8
#SBATCH --exclusive
source /etc/profile >/dev/null 2>&1 || true
module load chem CP2K/2026.2-foss-2025b-cpu >/dev/null 2>&1
set -u
D=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/02_Claude/0094_pr7106_gw_parallel_perf
L=/scratch/hpc-prf-metdyn/eprop2d1_Jan/54_Claude/gw_p43_rpa_rirs_small_cell_full_kp/0000_build_otus_forces/libint_install
export OMP_NUM_THREADS=8 OMP_PROC_BIND=close OMP_PLACES=cores OMP_STACKSIZE=256M OPENBLAS_NUM_THREADS=1
ulimit -s unlimited
echo "nodes $SLURM_JOB_NODELIST"
for CODE in master pr; do
  W=$D/cases/$CASE/${SLURM_NNODES}n/$CODE; mkdir -p $W; cp $D/cases/$CASE/input.inp $W/; cd $W
  echo "$CODE start $(date)"
  CP2K_DATA_DIR=$D/source_$CODE/data LD_LIBRARY_PATH=$D/runtime_$CODE:$L/lib:$LD_LIBRARY_PATH \
    srun --cpus-per-task=8 --cpu-bind=cores --distribution=block:block $D/runtime_$CODE/cp2k.psmp -i input.inp -o output.out > cp2k.stdout 2> cp2k.stderr
  echo "$CODE exit $? $(date)"
done
