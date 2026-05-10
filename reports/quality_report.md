# Manufacturing Quality Report

## Executive Summary

The simulated process produced 5,000 observations across 100 production days. The process mean was 50.0321 with an estimated sigma of 0.1494. Cp was 1.12 and Cpk was 1.04, indicating a process that is close to capable but still affected by centering and drift risk.

## Capability Metrics

| Metric | Value |
|---|---:|
| LSL | 49.500 |
| USL | 50.500 |
| Mean | 50.0321 |
| Sigma | 0.1494 |
| Cp | 1.12 |
| Cpk | 1.04 |

## SPC Signals

- Out-of-control points: 0
- Sustained trend signals: 0
- Mean-shift signals: 15

## Top Defect Categories

| Defect Type | Count | Cumulative % |
|---|---:|---:|
| Scratch | 239 | 35.3% |
| Dimension | 162 | 59.1% |
| Surface | 123 | 77.3% |
| Contamination | 90 | 90.6% |
| Assembly | 64 | 100.0% |

## Visual Analysis

![Control chart](figures/control_chart.svg)

![Cpk analysis](figures/cpk_analysis.svg)

![Yield trend](figures/yield_trend.svg)

![Defect Pareto](figures/defect_pareto.svg)

## Recommendations

1. Investigate late-period mean-shift signals by machine and operator to determine whether process drift is related to equipment wear or setup changes.
2. Prioritize the largest Pareto defect categories before expanding improvement work to lower-frequency defects.
3. Re-center the process mean closer to the target dimension before increasing throughput, because Cpk is more sensitive to centering than Cp.
4. Continue monitoring daily X-bar behavior and yield trend to confirm whether corrective actions improve stability.
