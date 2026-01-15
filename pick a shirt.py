RS= int(input("How many red shirts are there?"))

BS= int(input("How many blue shirts are there?"))

WS= int(input("How many white shirts are there?"))
total=RS+BS+WS
prob_a=BS/total
prob_b=RS/total
prob_bga=prob_b
prob_a_and_b=RS/total*BS/total
print("The probability of picking a blue shirt is",prob_a)
print("The probability of picking a red shirt is",prob_b)
print("The probability of picking a red and a blue shirt is",prob_a_and_b)
print("Probability that the second shirt is red given that the first shirt is blue: ")
print(prob_bga)