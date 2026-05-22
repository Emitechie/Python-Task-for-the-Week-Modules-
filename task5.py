# Task 5: Use Your Custom Module
# Objective: Import and use your own module.
# Instructions:
# 1. Create a new Python file called test_mymath.py.
# 2. Import mymath.
# 3. Use the square, cube, and average functions and print results for:
# o square(7)
# o cube(4)
# o average([10, 20, 30, 40, 50])

# Answers

from mymath import square, cube, avr

print(square(7))
print(cube(4))
lst_avr = [10, 20, 30, 40, 50]
print(avr(lst_avr))