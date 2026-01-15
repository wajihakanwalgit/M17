import numpy as np
np.random.seed(0)   
puppies= np.array([1,0,1,1,1,1,0,0,0,0,1,1,1,1,1,1,1,1,1,1])
p=puppies.mean()
print(p)
std= puppies.std()
print(std)
var= puppies.var()
print(var)
np.random.choice(puppies,size=(1,5) replace=True)
np.random.choice(puppies,size=(1,5) replace=True).mean()
sample_props=[]
for i in range(1000):
    sample= np.random.choice(puppies,size=(1,5) replace=True)
    sample_props.append(sample.mean())
sample_props=np.array(sample_props)
print(sample_props.mean())
print(sample_props.std())

twenty_samples_props=[]
for i in range(1000):
    sample= np.random.choice(puppies,size=(1,20) replace=True)
    twenty_samples_props.append(sample.mean())

twenty_samples_props=np.array(twenty_samples_props)
print(twenty_samples_props.mean())
print(twenty_samples_props.std())
print(twenty_samples_props.var())