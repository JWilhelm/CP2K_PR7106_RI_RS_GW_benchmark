#!/bin/bash
# One line per run: case, nodes, code, state (done/abort/running), CP2K and run_gw time, G0W0 indirect gap.
cd /scratch/hpc-prf-dyncrys/eprop2d1_Jan/02_Claude/0094_pr7106_gw_parallel_perf/cases
for O in */*n/*/output.out; do
  t=$(grep -E "^ CP2K  " $O | awk '{print $NF}'); g=$(grep -E "^ run_gw " $O | awk '{print $NF}')
  gap=$(grep -E "G0W0(\+SOC)? indirect band gap" $O | tail -n1 | awk '{print $NF}')
  if grep -q "ABORT" $O || grep -qE "oom|Killed|CANCELLED|Segmentation" ${O%output.out}cp2k.stderr 2>/dev/null; then s=ABORT; elif [ -n "$t" ]; then s=done; else s="running: $(tail -n1 $O | cut -c1-60 | xargs)"; fi
  printf "%-34s %-3s %-6s %-8s CP2K %8s  run_gw %8s  gap %s\n" ${O%%/*} $(echo $O | cut -d/ -f2,3 | tr / ' ') "$s" "$t" "$g" "$gap"
done
