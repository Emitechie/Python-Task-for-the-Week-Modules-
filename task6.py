# 1. Generate a list of 10 random integers between 1 and 100 using random.
# 2. Print the sum, minimum, maximum, and average of the list using your mymath module for average.
# 3. For each number in the list:
# o Print the square root (math.sqrt)
# o Print the factorial (math.factorial) — skip numbers > 20.
# 4. Print today’s date and the day of the week for each number interpreted as days added to today (datetime.timedelta).

# Answers
import random as ran
from mymath import avr
from math import sqrt, factorial
from datetime import datetime as dt, timedelta as td

def ra_int(num1, num2):
    log = ran.randint(num1, num2)
    return log

nums = []

for ng in range(10):
    reg_int = ra_int(1, 100)
    nums.append(reg_int)

print(nums)

print(sum(nums))
print(min(nums))
print(max(nums))
print(avr(nums))

for num in nums:
    print("Squareroot |", sqrt(num))

for nu in nums:
    if nu < 21:
        print("Factorial |", factorial(num))

for n in nums:
        now = (dt.today().date())
        future_ran = (now + td(days=n))
        print(dt.strftime(future_ran, "%A"))