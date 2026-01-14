def prob_a_and_b(a,b,total):
    prob_a=orange/total
    prob_bga=blue/(total-1)
    prob_AandB=prob_a * prob_bga
    return round(prob_AandB,3)

orange=int(input("How many oranges are there? "))
blue=int(input("How many blue balls are there? "))
total=orange+blue
print(prob_a_and_b(orange,blue,total))
print("probablity of picking an orange first and then a blue is")
u