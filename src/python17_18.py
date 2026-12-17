import os
import numpy as np
import pandas as pd
import statsmodels.stats.api as sms

os.makedirs('src/output', exist_ok=True)


# Required sample size calculation
baseline_p = 0.10
target_p = 0.12
alpha = 0.05
power = 0.80

effect_size = sms.proportion_effectsize(baseline_p, target_p)
required_n_per_group = int(np.ceil(
    sms.NormalIndPower().solve_power(
        effect_size=effect_size, 
        power=power, 
        alpha=alpha, 
        ratio=1.0
    )
))

report_text = f"""================ TASK 17 & 18: A/B EXPERIMENT & POWER ANALYSIS ================

PART 1: EXPERIMENT POWER ANALYSIS
----------------------------------
Baseline Completion (Control):         10.0%
Minimum Meaningful Improvement:        12.0%
Significance Level (Alpha):            0.05
Target Statistical Power (1 - Beta):   80.0%
Required Sample Size per Group:        {required_n_per_group:,} users
Total Required Experiment Sample:      {required_n_per_group * 2:,} users

PART 2: SCENARIO INTERPRETATION
----------------------------------
Scenario A (Control 10.0%, Treatment 12.4%, p-value = 0.0001):
  -> Statistically Significant Lift (+2.4%).
  -> RECOMMENDATION: Full Rollout across 100% of user traffic.

Scenario B (Control 10.0%, Treatment 10.1%, p-value = 0.72):
  -> Statistically Insignificant. Difference is random noise.
  -> RECOMMENDATION: Stop experiment and roll back feature.

Scenario C (Control 10.0%, Treatment 12.0%, n = 2,000 per group, p-value = 0.11):
  -> Promising +2.0% lift, but test is UNDERPOWERED (n = 2,000 < required {required_n_per_group:,}).
  -> RECOMMENDATION: EXTEND EXPERIMENT until sample reaches {required_n_per_group:,} per group.

PART 3: EXECUTIVE ANSWERS
---------------------------
Question 1: Is the current experiment adequately powered?
  -> NO. Current sample size of 2,000/group yields only ~48% power, carrying a high risk of Type II error.

Question 2: If observed uplift is +2% but p = 0.11, what should the bank do?
  -> DO NOT roll out yet, and DO NOT discard the feature. Extend data collection to reach {required_n_per_group:,} users per group.

Question 3: Final Action Recommendation
  -> EXTEND EXPERIMENT. Increasing sample size to {required_n_per_group:,} per group will achieve 80% power and yield a definitive decision at alpha = 0.05.
=================================================================================
"""

print(report_text)

with open('src/output/task17_18_ab_test_report.txt', 'w', encoding='utf-8') as f:
    f.write(report_text)

print(" Saved output/task17_18_ab_test_report.txt")