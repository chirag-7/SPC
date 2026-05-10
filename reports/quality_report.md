# Manufacturing Quality Report

## Executive Summary

The simulated process produced 5,000 observations across 100 production days. The process mean was 50.0321 with an estimated sigma of 0.1494. Cp was 1.12 and Cpk was 1.04, indicating a process that is close to capable but still affected by centering and drift risk.

## Manufacturing Insights

- The process achieved Cp = 1.12 and Cpk = 1.04, suggesting that the process variation is close to acceptable but the process is not perfectly centered.
- Mean-shift signals appeared in the later production period, which may indicate equipment wear, tool drift, or setup change.
- Scratch, Dimension and Surface defects accounted for the majority of observed defects, so improvement work should start from surface handling and dimensional control.
- Machine-level comparison should be used to identify whether one machine contributes disproportionately to yield loss or dimensional shift.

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

## Machine-Level Root Cause Analysis

Machine M4 showed a higher dimensional offset and lower Cpk (0.96), which suggests that fixture calibration, tool wear, or machine-specific setup variation should be investigated first.

Machine M3 produced the highest defect count (190 defects), making it a good starting point for root-cause analysis.

| Machine | Mean Dimension | Cp | Cpk | Yield Rate | Defect Count |
|---|---:|---:|---:|---:|---:|
| M1 | 50.0160 | 1.16 | 1.12 | 97.01% | 167 |
| M2 | 50.0437 | 1.12 | 1.02 | 96.96% | 162 |
| M3 | 49.9897 | 1.16 | 1.13 | 96.87% | 190 |
| M4 | 50.0844 | 1.15 | 0.96 | 96.81% | 159 |

## Operator-Level Defect Rate

| Operator | Records | Defect Count | Defect Rate | Yield Rate |
|---|---:|---:|---:|---:|
| Chen | 977 | 142 | 14.53% | 96.85% |
| Emma | 956 | 132 | 13.81% | 96.90% |
| Ava | 1011 | 138 | 13.65% | 96.91% |
| Ben | 1019 | 132 | 12.95% | 96.94% |
| Diaz | 1037 | 134 | 12.92% | 96.96% |

## Visual Analysis

![Control chart](figures/control_chart.svg)

![Cpk analysis](figures/cpk_analysis.svg)

![Yield trend](figures/yield_trend.svg)

![Defect Pareto](figures/defect_pareto.svg)

![Cpk by machine](figures/machine_cpk.svg)

![Yield by machine](figures/machine_yield.svg)

![Defects by machine](figures/machine_defects.svg)

## Method Notes

For simplicity, this project estimates X-bar control limits using the empirical standard deviation of daily subgroup means. A future improvement is to implement classical X-bar/R control limits using A2, D3 and D4 constants.

## Recommendations

1. Investigate late-period mean-shift signals by machine and operator to determine whether process drift is related to equipment wear or setup changes.
2. Prioritize the largest Pareto defect categories before expanding improvement work to lower-frequency defects.
3. Re-center the process mean closer to the target dimension before increasing throughput, because Cpk is more sensitive to centering than Cp.
4. Continue monitoring daily X-bar behavior and yield trend to confirm whether corrective actions improve stability.
