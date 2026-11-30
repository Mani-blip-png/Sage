
# Basic if statement

age = 25

if age >= 18:
    print("You are eligible to vote")


# if-else statement

temperature = 15

if temperature > 25:
    print("Hot weather")
else:
    print("Cool weather")


# if-elif-else

marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")


# Multiple conditions

experience = 5
skills = ["Python", "Machine Learning", "GenAI"]

if experience >= 5 and "Python" in skills:
    print("Eligible for Senior AI Engineer role")
else:
    print("Not eligible")


# Nested if

age = 25
salary = 50000

if age >= 18:
    if salary >= 30000:
        print("Loan eligibility criteria satisfied")
    else:
        print("Insufficient salary")
else:
    print("Age criteria not satisfied")


