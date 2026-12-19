#!/bin/bash
# Noctua 2 build of CP2K for the PR 7106 benchmark. Usage: CODE=master|pr NJ=24 ./build.sh
set -euo pipefail
D=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/02_Claude/0094_pr7106_gw_parallel_perf/$CODE; R=runtime
S=/opt/software/pc2/SPACK/spack/opt/spack/linux-zen3
L=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/54_Claude/gw_p43_rpa_rirs_small_cell_full_kp/0000_build_noctua_f2/libint_l7/install
W=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/30_cp2k_magnetic_scf/0000_build_noctua_merge8/deps/libwignernj-0.8.0
CM=/opt/software/pc2/EB-SW/software/CMake/3.31.8-GCCcore-14.3.0/bin/cmake
module --force purge; module load DefaultModules; module load toolchain; module load foss/2025b
export TMPDIR=$D/tmp; mkdir -p $TMPDIR
NJ=${NJ:-48}
date; hostname
cd $D
(cd source && git log --oneline -1)
[ -f $D/build/CMakeCache.txt ] || $CM -S $D/source -B $D/build \
  -DBUILD_SHARED_LIBS=ON -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_COMPILER=$(which gcc) -DCMAKE_CXX_COMPILER=$(which g++) -DCMAKE_Fortran_COMPILER=$(which gfortran) \
  -DCMAKE_Fortran_FLAGS=-ffree-line-length-none \
  -DCP2K_BLAS_INTERFACE=32bits -DCP2K_BLAS_THREADING=gnu-thread -DCP2K_BLAS_VENDOR=OpenBLAS \
  -DCP2K_SCALAPACK_VENDOR=GENERIC -DCP2K_USE_ACCEL=NONE -DCP2K_WITH_GPU=NONE -DCP2K_USE_MPI=ON \
  -DCP2K_USE_LIBINT2=ON -DCP2K_USE_LIBXC=ON -DCP2K_USE_DBCSR_CONFIG=ON -DCP2K_USE_SPGLIB=ON \
  -DCP2K_USE_GREENX=OFF -DCP2K_USE_COSMA=OFF -DCP2K_USE_ELPA=OFF -DCP2K_USE_DLAF=OFF \
  -DCP2K_ENABLE_FFTW3_OPENMP_SUPPORT=ON -DCP2K_ENABLE_FFTW3_THREADS_SUPPORT=OFF \
  -DLibint2_DIR=$L/lib/cmake/libint2 -DCP2K_LIBINT2_MOD_FILE=$L/include/libint_f.mod \
  -DDBCSR_DIR=$S/dbcsr-2.10.0-pccg3sb2vobymsktjlzkq4xs6afvmstw/lib64/cmake/dbcsr \
  -DLibxc_DIR=$S/libxc-7.1.2-blvek6q64thlh334bczaedil5wqw22ki/lib64/cmake/Libxc \
  -DSpglib_DIR=$(ls -d $S/spglib-2.1.0-pgi63e6zyx3ygwclmzrcwznbeklxooc7/lib*/cmake/Spglib | head -1) \
  -Dwignernj_DIR=$W/lib/cmake/wignernj \
  -DBoost_INCLUDE_DIR=/opt/software/pc2/EB-SW/software/Boost/1.88.0-GCC-14.3.0/include > $D/configure.log 2>&1 || { tail -40 $D/configure.log; echo CLAUDE_CONFIGURE_FAIL; exit 1; }
nice -n 15 $CM --build $D/build --target cp2k-bin -j $NJ > $D/build.log 2>&1 || { grep -B2 -A12 -i " error" $D/build.log | head -80; echo CLAUDE_BUILD_FAIL; exit 1; }
rm -rf $D/$R; mkdir -p $D/$R
cp $D/build/bin/cp2k.psmp $D/build/src/libcp2k.so.* $D/$R/
LD_LIBRARY_PATH=$D/$R:$L/lib:${LD_LIBRARY_PATH:-} ldd $D/$R/cp2k.psmp | grep -E "libint|spglib|xc|dbcsr|wignernj|not found" | sort -u
date
echo CLAUDE_BUILD_OK
