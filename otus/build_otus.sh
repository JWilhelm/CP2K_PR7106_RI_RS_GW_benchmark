#!/bin/bash
# Builds CP2K master f7a13fcd67 and PR 7106 head a9d39bfb9e on the Otus login node, one after the other, -j 12, nice.
set -o pipefail
B=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/02_Claude/0094_pr7106_gw_parallel_perf
L=/scratch/hpc-prf-metdyn/eprop2d1_Jan/54_Claude/gw_p43_rpa_rirs_small_cell_full_kp/0000_build_otus_forces/libint_install
source /etc/profile >/dev/null 2>&1 || true
module load chem CP2K/2026.2-foss-2025b-cpu >/dev/null 2>&1
G=/opt/software/pc2/EB-SW/software/GCCcore/14.3.0/bin
export PATH=/opt/software/pc2/EB-SW/software/CMake/4.0.3-GCCcore-14.3.0/bin:$G:$PATH
export PYTHONPATH=/opt/software/pc2/SPACK/spack/opt/spack/linux-zen4/py-fypp-3.2-4ekmxj62sneeumdl3mvuwewryxu7yony/lib/python3.13/site-packages
export TMPDIR=$B/tmp; mkdir -p $TMPDIR
cd $B
for T in master pr; do
  if [ ! -f build_$T/CMakeCache.txt ]; then
  cmake -S source_$T -B build_$T -DCMAKE_BUILD_TYPE=Release -DCP2K_USE_MPI=ON -DCP2K_USE_LIBXC=ON -DCP2K_USE_LIBINT2=ON \
    -DLibint2_DIR=$L/lib/cmake/libint2 -DCP2K_LIBINT2_MOD_FILE=$L/include/libint_f.mod \
    -DCP2K_USE_SPGLIB=ON -DSpglib_DIR=/opt/software/pc2/SPACK/spack/opt/spack/linux-zen5/spglib-2.7.0-gss2ebe26lxrzegrnxg7pip5x452axam/lib64/cmake/Spglib \
    -Dwignernj_DIR=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/39_gw_p44/0031_valence_sigma_c/deps/wignernj/lib/cmake/wignernj \
    -DCMAKE_C_COMPILER=$G/gcc -DCMAKE_CXX_COMPILER=$G/g++ -DCMAKE_Fortran_COMPILER=$G/gfortran -DCMAKE_Fortran_FLAGS=-ffree-line-length-none > configure_$T.log 2>&1 || { echo CONFIGURE_FAIL_$T; exit 1; }
  fi
  nice -n 10 cmake --build build_$T --target cp2k-bin -j 12 > build_$T.log 2>&1 || { echo BUILD_FAIL_$T; exit 1; }
  rm -rf runtime_$T; mkdir -p runtime_$T; cp build_$T/bin/cp2k.psmp build_$T/src/libcp2k.so.* runtime_$T/
  echo BUILD_OK_$T $(date)
done
