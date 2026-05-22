# Task 2: Random Module
# Objective: Use random for generating random numbers and selections.
# Instructions:
# 1. Import the random module.
# 2. Generate a random integer between 1 and 100.
# 3. Generate a random float between 0 and 1.
# 4. Choose a random item from the list: ["Python", "Java", "C++", "JavaScript"].
# 5. Shuffle the list [10, 20, 30, 40, 50].
# 6. Generate a list of 5 random integers between 10 and 50 and store it in a variable rand_list.

# Answers
import random as ran

# print(dir(ran))

randint = ran.randint(1, 100)
print(randint)

random = ran.uniform(0,1)
print(random)

coding_choice = ["Python", "Java", "C++", "JavaScript"]
print(ran.choice(coding_choice))

nums = [10, 20, 30, 40, 50]
ran.shuffle(nums)
print(nums)

def ra_int(num1, num2):
    log = ran.randint(num1, num2)
    return log

rand_list = []

for r in range(5):
    num_gen = ra_int(10,50)
    rand_list.append(num_gen)

print(rand_list)