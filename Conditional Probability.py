def a_and_(a,b):
    if a==1:
        prob_student=0.3
        if b==1:
            prob_dinning=0.75
        else:
            prob_dining=0.25
        print("The probability of student going to dining hall is",prob_dining)

    if a==2:
        prob_student=0.7
        if b==1:
            prob_dining=0.6
        else:
            prob_dining=0.4
        print("The probability of student going to dining hall is",prob_dining)
    prob_a_and_b=prob_student*prob_dining
    return round(prob_a_and_b,3)

print("Enter 1 for student going to library and 2 for student going to dining hall" )
a=int(input())
print("Enter 1 for student going to library and 2 for student going to dining hall")
b=int(input())
print(a_and_(a,b))
print("The probability of student going to library and dining hall is",a_and_(a,b))
print("The probability of student going to library or dining hall is",a_or_(a,b))