# SPC-based Process Capability Analysis for Manufacturing Data

This project simulates a manufacturing quality dataset and applies Statistical Process Control (SPC) and process capability analysis to evaluate whether a production process is stable and capable of meeting engineering specifications.

It is structured as a portfolio-ready analytics project: reproducible data generation, modular Python source code, chart outputs, and an executive-style quality report.

## Project Highlights

- Simulates 5,000 manufacturing observations with batch, machine, operator, process settings, dimension measurements, defect types, and yield rate.
- Calculates process capability metrics using:

```text
Cp = (USL - LSL) / (6 * sigma)
Cpk = min((USL - mean) / (3 * sigma), (mean - LSL) / (3 * sigma))
```

- Builds SPC control limits and identifies out-of-control signals, sustained trends, and mean shifts.
- Produces four required quality visuals:
  - X-bar control chart
  - Cpk capability analysis chart
  - Yield trend chart
  - Defect Pareto chart
- Generates an English `quality_report.md` suitable for GitHub and resume discussion.

## Repository Structure

```text
.
+-- data/
|   +-- README.md
+-- reports/
|   +-- quality_report.md
|   +-- figures/
|       +-- control_chart.svg
|       +-- cpk_analysis.svg
|       +-- yield_trend.svg
|       +-- defect_pareto.svg
+-- src/
|   +-- config.py
|   +-- data_simulation.py
|   +-- main.py
|   +-- report.py
|   +-- spc.py
|   +-- visualization.py
+-- tests/
|   +-- test_spc_metrics.py
+-- requirements.txt
+-- README.md
```

## Quick Start

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the full pipeline:

```bash
python -m src.main
```

The pipeline writes generated data to `data/manufacturing_quality_data.csv`, chart files to `reports/figures/`, and the final report to `reports/quality_report.md`.

Run tests:

```bash
pytest
```

## Resume Bullet Example

Built a Python-based SPC and process capability analytics project for simulated manufacturing data, generating 5,000 production records, calculating Cp/Cpk, detecting control-limit violations and process shifts, and producing automated quality charts and an executive quality report.
