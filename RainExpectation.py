import scipy.stats as stats
prob_1= stats.poisson.pmf(1, 0.5)
print(prob_1)
prob_2= stats.poisson.pmf(12, 10)+ stats.poisson.pmf(11, 10)+ stats.poisson.pmf(10, 10)
print(prob_2)
