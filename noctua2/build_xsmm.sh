#!/bin/bash
# CP2K f7a13fcd67 (current CP2K master before PR 7106) built with the recipe of the 27 Nov 2026 benchmark build
# (34_CP2K_benchmarks_LRZ/build/build_master.sh: libxsmm 2.1.0, Spack libint 2.11.2; GreenX off as in the PR 7106 build), to separate
# build options from code changes in the GW timing comparison. Run on a Noctua 2 login node.
set -eo pipefail
D=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/02_Claude/0094_pr7106_gw_parallel_perf
B=$D/master_xsmm
R=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/34_CP2K_benchmarks_LRZ/build
S=/opt/software/pc2/SPACK/spack/opt/spack/linux-zen3
G=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/32_RTBSE_RI_AUTO_RIRS_OPTIMIZATION/0000_build/greenx
W=$R/libwignernj
mkdir -p $B/tmp; export TMPDIR=$B/tmp
module --force purge; module load DefaultModules toolchain/foss/2025b
CM=/opt/software/pc2/EB-SW/software/CMake/3.31.8-GCCcore-14.3.0/bin/cmake
date; (cd $D/master/source && git log -1 --format="%h %ad %s" --date=short)

$CM -S $D/master/source -B $B/build -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_COMPILER=gcc -DCMAKE_CXX_COMPILER=g++ -DCMAKE_Fortran_COMPILER=gfortran \
  -DCMAKE_PREFIX_PATH="$W/install" \
  -DCP2K_USE_MPI=ON -DCP2K_BLAS_VENDOR=OpenBLAS -DCP2K_BLAS_THREADING=gnu-thread -DCP2K_SCALAPACK_VENDOR=GENERIC \
  -DCP2K_USE_LIBINT2=ON -DLibint2_DIR=$S/libint-2.11.2-sor7fly756f6owyx6oworvpap6ofjdcy/lib/cmake/libint2 \
  -DCP2K_USE_LIBXC=ON -DLibxc_DIR=$S/libxc-7.1.2-blvek6q64thlh334bczaedil5wqw22ki/lib64/cmake/Libxc \
  -DDBCSR_DIR=$S/dbcsr-2.10.0-pccg3sb2vobymsktjlzkq4xs6afvmstw/lib64/cmake/dbcsr \
  -DCP2K_USE_LIBXSMM=ON -Dlibxsmm_DIR=$S/libxsmm-2.1.0-de3aroyxuccnwlzjtgy3xynjpqdbrjmg/lib64/cmake/libxsmm \
  -Dlibxs_DIR=$S/libxs-1.0.0-buuvydmk4zba2nn3soeyfz5pgc5zyiut/lib64/cmake/libxs \
  -DBoost_INCLUDE_DIR=$S/boost-1.90.0-7k43d4v3zsmyviyoxl6rguwfrmkyx3de/include \
  -DCP2K_USE_GREENX=OFF > $B/configure.log 2>&1 || { tail -40 $B/configure.log; echo CLAUDE_CONFIGURE_FAIL; exit 1; }
nice -n 10 $CM --build $B/build --target cp2k-bin -j 24 > $B/build.log 2>&1 || { grep -B2 -A12 -i " error" $B/build.log | head -80; echo CLAUDE_BUILD_FAIL; exit 1; }
rm -rf $B/runtime; mkdir -p $B/runtime; cp $B/build/bin/cp2k.psmp $B/build/src/libcp2k.so.* $B/runtime/
date; echo CLAUDE_BUILD_OK
