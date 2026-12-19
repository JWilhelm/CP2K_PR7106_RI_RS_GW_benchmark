#!/bin/bash
# Same input cases/$CASE/input.inp run with several CP2K builds one after the other on the same node(s), to tell
# build options from code changes. $BUILDS: list of name=runtime_dir:data_dir. Output in
# cases/$CASE/${SLURM_NNODES}n_builds/<name>. 16 MPI ranks x 8 OpenMP threads per node.
#SBATCH --ntasks-per-node=16
#SBATCH --cpus-per-task=8
#SBATCH --exclusive
#SBATCH --mem=0
set -u
module --force purge; module load DefaultModules; module load toolchain; module load foss/2025b
D=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/02_Claude/0094_pr7106_gw_parallel_perf
L=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/54_Claude/gw_p43_rpa_rirs_small_cell_full_kp/0000_build_noctua_f2/libint_l7/install
export OMP_NUM_THREADS=8 OMP_PROC_BIND=close OMP_PLACES=cores OMP_STACKSIZE=256M OPENBLAS_NUM_THREADS=1
ulimit -s unlimited
for B in $BUILDS; do
  NAME=${B%%=*}; RT=${B#*=}; RT=${RT%%:*}; DATA=${B##*:}
  W=$D/cases/$CASE/${SLURM_NNODES}n_builds/$NAME; mkdir -p $W; cp $D/cases/$CASE/input.inp $W/; cd $W
  echo "$NAME $(date)"
  CP2K_DATA_DIR=$DATA LD_LIBRARY_PATH=$RT:$L/lib:$LD_LIBRARY_PATH \
    srun --cpus-per-task=8 --cpu-bind=cores --distribution=block:block $RT/cp2k.psmp -i input.inp -o output.out > cp2k.stdout 2> cp2k.stderr
  grep -E "^ CP2K  " output.out | tail -1
done
