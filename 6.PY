import numpy as np
import matplotlib.pyplot as plt


num_samples = 1000
sample_size = 30


population = np.random.randint(1, 7, size=100000)

sample_means = []

for _ in range(num_samples):
    sample = np.random.choice(population, sample_size)
    sample_means.append(np.mean(sample))

plt.hist(sample_means, bins=30)
plt.title("Central Limit Theorem Demonstration (Dice Rolls)")
plt.xlabel("Sample Mean")
plt.ylabel("Frequency")
plt.show()
