import scipy.stats as stats
prob_1= 1-stats.poisson.cdf(20,15)
print(prob_1)
prob_2= stats.poisson.cdf(21,15)-stats.poisson.cdf(16,15)
print(prob_2)
