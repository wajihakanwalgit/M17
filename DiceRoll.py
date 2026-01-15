import numpy as np

die_sides = int(input("how many sides does your die have?   "))
die=range(1,die_sides)
num_rolls=int(input("how many times do you want to roll the die?   "))
result= np.random.choice(die, num_rolls)
print(result)