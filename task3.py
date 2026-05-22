# Task 3: Datetime Module
# Objective: Use datetime to work with dates and times.
# Instructions:
# 1. Import the datetime module.
# 2. Print the current date and time.
# 3. Print today’s date only.
# 4. Calculate the date 20 days from today.
# 5. Print the day of the week for your birthday this year.
# 6. Calculate the number of days remaining until the end of the year.

from datetime import datetime, timedelta, date

# print(dir(datetime))

current_date_time = datetime.today()
print(current_date_time)

date_only = datetime.today().date()
print(date_only)

future_date = date_only + timedelta(days=20)
print(future_date)

birth_day = "2026-02-21"
f_birth = datetime.strptime(birth_day, "%Y-%m-%d").date()

w_birth = datetime.strftime(f_birth, "%A")
print("The Day of My birthday is on", w_birth)

end_year_date = "2026-12-31"
f_end = datetime.strptime(end_year_date, "%Y-%m-%d").date()
Remain_days = f_end - date_only
print(Remain_days)