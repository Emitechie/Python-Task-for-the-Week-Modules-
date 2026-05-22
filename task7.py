# Task 7: Extra Challenge (Optional Because it is tougher)
# Objective: Simulate a simple game or calculation using modules.
# Instructions:
# 1. Create a dice roll simulator using random.randint(1,6).
# 2. Simulate rolling two dice 10 times and print each result.
# 3. Calculate the total sum of rolls and average roll.
# 4. Print the date and time each roll was generated (datetime.datetime.now()).
# 5. Use a custom function in mymath.py to compute the square of each total sum.
# Hints
# • Import all modules at the top of your file.
# • Place mymath.py in the same folder as your test scripts.
# • Use functions from math, random, and datetime as appropriate.
# • Print results clearly for each task to verify correctness.

# Answers
import random
from time import sleep as sp
from mymath import avr, square
from datetime import datetime

def ra_int(num1, num2):
    log = random.randint(num1, num2)
    return log



for n in range(10):
    dice1 = ra_int(1,6)
    dice2 = ra_int(1, 6)
    dicel_lst = [dice1, dice2]
    sp(3)
    print(f"FristDice ({dice1}):({dice2}) SecondDice --Time and Date Generateded: {datetime.today().now().strftime("%H:%M:%S|%d-%m-%Y")}")
    total = dice1 + dice2
    print(f"Total|Score = {total}\nAverage|Score = {avr(dicel_lst)}\nDouble|Total|score = {square(total)}")