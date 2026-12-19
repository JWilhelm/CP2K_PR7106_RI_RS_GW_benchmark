#!/bin/bash
# Build CP2K at each commit given as argument (own clone bisect/source, one worktree per commit) with the recipe of
# the PR 7106 benchmark build (build.sh), for the search of the GW slowdown between 27 Nov and 18 Dec 2026.
# Binaries in bisect/<commit>/runtime. Run on a Noctua 2 login node.
set -uo pipefail
D=/scratch/hpc-prf-dyncrys/eprop2d1_Jan/02_Claude/0094_pr7106_gw_parallel_perf
X=$D/bisect; mkdir -p $X
[ -d $X/source ] || git clone -q https://github.com/cp2k/cp2k.git $X/source
cd $X/source && git fetch -q origin
for C in "$@"; do
  H=$(git rev-parse --short=10 $C)
  [ -x $X/$H/runtime/cp2k.psmp ] && { echo "$H exists"; continue; }
  mkdir -p $X/$H; rm -rf $X/$H/source; git worktree add -f --detach $X/$H/source $H -q
  (cd $X/$H/source && git log -1 --format="%h %ad %s" --date=short)
  CODE=bisect/$H NJ=32 $D/build.sh > $X/$H/build.out 2>&1
  tail -1 $X/$H/build.out
done
