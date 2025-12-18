# Lifecycle Data Graph — Proof of Concept

This repository presents a lightweight proof of concept illustrating how
motorsport component lifecycle data can be structured to support traceability
and sustainability reasoning.

The objective is not to compute accurate emissions, but to demonstrate how
data architecture influences the robustness of sustainability workflows.

## What this POC shows
- Component-centric lifecycle representation
- Version coexistence and traceability
- Explicit linkage between events, processes and sustainability assumptions
- Temporal reconstruction of lifecycle states

## Scope
The dataset is intentionally simplified and uses fictional data.

## How to use this POC
This project is written in **Python**.

### Prerequisites
- Python 3 installed on your system

### Setup & Run

1. **Install Python**  

Download Python from https://www.python.org/downloads/  
During installation on Windows, make sure to check **“Add Python to PATH"**.

Verify installation:
```bash
python --version
```

2. **Install pip (if not already installed)**

Check if pip is available:
```bash
pip --version
```
If pip is not installed, run:
```bash
python get-pip.py
```

3. **Install dependencies**

This project relies on the networkx library.

Install it using:
```bash
pip install networkx
```
If pip is not recognized, use:
```bash
python -m pip install networkx
```

4. **Run the project**

Open a terminal in the root directory of the project and run:

```bash
python ./src/queries.py
```