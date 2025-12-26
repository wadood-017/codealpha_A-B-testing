import pandas as pd
import numpy as np
from scipy import stats

control_users = 1000
control_conversions = 120

variant_users = 1000
variant_conversions = 150

control_rate = control_conversions / control_users
variant_rate = variant_conversions / variant_users

print("Control Conversion Rate:", control_rate)
print("Variant Conversion Rate:", variant_rate)

from statsmodels.stats.proportion import proportions_ztest

counts = np.array([variant_conversions, control_conversions])
nobs = np.array([variant_users, control_users])

z_stat, p_value = proportions_ztest(counts, nobs)

print("Z-statistic:", z_stat)
print("P-value:", p_value)

import statsmodels.api as sm

confint = sm.stats.proportion_confint(
    variant_conversions, variant_users, alpha=0.05, method='normal'
)

print("95% Confidence Interval:", confint)


import matplotlib.pyplot as plt

rates = [control_rate, variant_rate]
labels = ['Control', 'Variant']

plt.bar(labels, rates)
plt.ylabel('Conversion Rate')
plt.title('A/B Testing Conversion Comparison')
plt.show()
