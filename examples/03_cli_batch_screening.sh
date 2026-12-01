#!/usr/bin/env bash
set -euo pipefail

# Screen Itraconazole and Fenofibrate across any polymer library CSV
pharmapolyscope screen \
  --drug data/user_drugs/drg-0001.json \
  --polymers data/verified_n8_polymers.csv \
  --loading 0.30 \
  --seed 42 \
  --mode research \
  --out results/cli_itraconazole_n8

pharmapolyscope screen \
  --drug data/user_drugs/drg-0002.json \
  --polymers data/verified_n8_polymers.csv \
  --loading 0.30 \
  --seed 42 \
  --mode research \
  --out results/cli_fenofibrate_n8
