import numpy as np
# Fifty Challenging Problems in Probability by Frederick Mosteller

# Question13
#Coupons in cereal boxes are numbered I to 5, and a set of one of each is required for a prize. 
# With one coupon per box, how many boxes on the average are required to make a complete set? 

# Getting first number, the probability = P(1)= 1
# Second number = P(2) = 4/5
# Third number = P(3) = 3/5
# Forth number = P(4) = 2/5
# Last number = P(5) = 1/5
p = np.array([1, 4/5, 3/5, 2/5, 1/5])

exp_time = 1/p # Expected waiting time = 1/P 
# Add all the probability start from the beginning

print(np.sum(exp_time))