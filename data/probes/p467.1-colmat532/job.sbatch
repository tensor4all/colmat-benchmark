#!/bin/bash
#SBATCH -p cpu
#SBATCH -w keyaki
#SBATCH -n 1
#SBATCH -c 60
#SBATCH -t 45
#SBATCH --nice=14500
#SBATCH -J A-p467-1-colmat532
#SBATCH -o logs/slurm-%x-%j.out

set -euo pipefail
cd "$SLURM_SUBMIT_DIR"
./run.sh
