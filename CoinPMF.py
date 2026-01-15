import scipy.stats as stats
import numpy as np
import matplotlib.pyplot as plt

x=3

n = 10
p = 0.5
prob_1=stats.binom.pmf(x,n,p)
print(prob_1)
