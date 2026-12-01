# Installation Guide

## Prerequisites

- **Python**: 3.11 or higher (verified on 3.11, 3.12, 3.13, and 3.14)
- **Node.js**: 18+ / 20 LTS (only required if rebuilding the React frontend)
- **RDKit**: `>=2024.3.5` (automatically resolved via `pip` or `conda`)

## Setup Environment

### Option A: Using `pip` & Virtual Environment (Standard)

```bash
git clone https://github.com/Tushar-470/PharmaPolySCOPE.git
cd PharmaPolySCOPE
python -m venv .venv

# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
# Linux / macOS:
source .venv/bin/activate

pip install --upgrade pip
pip install -r requirements-dev.txt
pip install -e .
```

### Option B: Minimal Core CLI Only

```bash
pip install -r requirements.txt
pip install -e .
```

### Option C: Conda Environment

```bash
conda create -n pharmapolyscope python=3.12 -y
conda activate pharmapolyscope
conda install -c conda-forge rdkit -y
pip install -e ".[web]"
```

### Option D: Docker Container

```bash
docker compose up --build
# Opens FastAPI + React Web UI at http://127.0.0.1:8000
```

## Verify Installation

```bash
pharmapolyscope --version
python scripts/validate_final_dataset.py
```
