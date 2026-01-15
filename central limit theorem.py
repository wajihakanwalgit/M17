import numpy as np
import matplotlib.pyplot as plt

num=[2,10,65,200]
mean=[]

for j in  num:
     np.random.seed(1)
     x=[numpy.mean(numpy.random.randint(0,1,j)) for i in range(1000)]
     mean.append(np.mean(x))

k=0

fig ,ax =plt.subplots()
for i in num:
     ax.hist(x[k],bins=20, density=True, alpha=0.5, label=f'N={i}')
     k+=1
ax.legend(loc='upper right')
plt.show()
plt.plot(num,mean)
plt.show()
print(mean)
