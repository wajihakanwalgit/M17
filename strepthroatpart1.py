def find_prob(a,b):
    if a==1:
        prob_a=0.2
        if b==1:
            prob_bga=0.85
        elif b==2:
            prob_bga=0.15
        else:
            print("Invalid input")
        prob_a_and_b=prob_a*prob_bga
        print("probability of b given a:",prob_bga)
        print("The probability of having strep throat given a positive antigen test is",prob_a_and_b)
    elif a==2:
        prob_a=0.8
        if b==1:
            prob_bga=0.02
        elif b==2:
            prob_bga=0.98
        else:
            print("Invalid input")
        prob_a_and_b=prob_a*prob_bga
        print("probability of b given a:",prob_bga)
        print("The probability of having strep throat given a positive antigen test is",prob_a_and_b)
    else:
        print("Invalid input")
a=int(input("Enter 1 if you have a sore throat or 2 if you don't:"))
b=int(input("Enter 1 if you have a positive antigen test or 2 if you have a negative antigen test:"))

find_prob(a,b)
