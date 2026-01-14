def pron_a_or_b(a,b,all_possible_outcome):
   prob_a=len(a)/all_possible_outcome
   prob_b=len(b)/all_possible_outcome

   inter= a.intersection(b)
   prob_inter=len(inter)/all_possible_outcome

   prob_a_or_b=prob_a+prob_b-prob_inter

   return prob_a_or_b

events={2,4,6}
greater_than_2={3,4,5,6}
all_possible_outcome={1,2,3,4,5,6}

print(pron_a_or_b(events,greater_than_2,all_possible_outcome))








