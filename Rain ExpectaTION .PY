from math import exp, factorial


def poisson_pmf(k, lam):
    return (lam ** k * exp(-lam)) / factorial(k)


lam = 10  

prob_12_or_more = 1 - sum(poisson_pmf(k, lam) for k in range(0, 12))


prob_12_to_18 = sum(poisson_pmf(k, lam) for k in range(12, 19))


print("Probability of observing 12 or more rainy days:", prob_12_or_more)
print("Probability of observing between 12 and 18 rainy days:", prob_12_to_18)
