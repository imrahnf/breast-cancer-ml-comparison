# import libraries
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import t

# values from the excel file
t_stat = 4.674921554
df = 58
alpha = 0.05
t_critical_two_tail = 2.001717484

# create grph
x = np.linspace(-5, 5, 1000) # higher number makes smoother curve
y = t.pdf(x, df)

# create plot
plt.figure(figsize=(10, 6))
sns.set_theme(style="whitegrid") # sns.set(style="whitegrid") was depracated

# plot the t-distribution
plt.plot(x, y, label=f't-distribution (df = {df})', color='blue')

# shade the critical regions
x_crit_right = np.linspace(t_critical_two_tail, 6, 50)
x_crit_left = np.linspace(-6, -t_critical_two_tail, 50)
plt.fill_between(x_crit_right, t.pdf(x_crit_right, df), color='red', alpha=0.3, label='Rejection Region (α = 0.05)')
plt.fill_between(x_crit_left, t.pdf(x_crit_left, df), color='red', alpha=0.3)

# t-stat lines
plt.axvline(t_stat, color='green', linestyle='--', label=f't-statistic @ ±{t_stat:.2f}')
plt.axvline(-t_stat, color='green', linestyle='--', alpha=1)

# labels and stuff
plt.title("Curve Representing the t-distribution with the t-Statistic and Rejection Regions")
plt.xlabel("t-value")
plt.ylabel("Probability")
plt.legend()
plt.tight_layout()
plt.show()