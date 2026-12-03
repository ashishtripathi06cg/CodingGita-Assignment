# ==========================================
# Topic-1 — Basic if Statements
# ==========================================

# Q1. Positive Number
num = int(input("Enter an integer: "))
if num > 0:
    print("Positive Number")

# Q2. Voting Eligibility Check
age = int(input("Enter age: "))
if age >= 18:
    print("Eligible to Vote")

# Q3. Temperature Warning
temp = float(input("Enter temperature in Celsius: "))
if temp > 40:
    print("High Temperature")

# Q4. Divisible by 5
num = int(input("Enter an integer: "))
if num % 5 == 0:
    print("Divisible by 5")

# Q5. Free Delivery
amount = float(input("Enter order amount: "))
if amount >= 1000:
    print("Free Delivery")

# Q6. Character Check
char = input("Enter a character: ")
if char == "A":
    print("You entered A")

# Q7. Password Length Check
password = input("Enter password: ")
if len(password) >= 8:
    print("Strong Length")

# Q8. Number of Digits
num = int(input("Enter an integer: "))
if 100 <= num <= 999:
    print("Three Digit Number")


# ==========================================
# Topic-2 — if-else Statements
# ==========================================

# Q9. Even or Odd
num = int(input("Enter an integer: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# Q10. Pass or Fail
marks = float(input("Enter marks: "))
if marks >= 40:
    print("Pass")
else:
    print("Fail")

# Q11. Adult or Minor
age = int(input("Enter age: "))
if age >= 18:
    print("Adult")
else:
    print("Minor")

# Q12. Number Sign
num = int(input("Enter an integer: "))
if num > 0:
    print("Positive")
else:
    print("Non-Positive")

# Q13. Divisible by 3
num = int(input("Enter an integer: "))
if num % 3 == 0:
    print("Divisible by 3")
else:
    print("Not Divisible by 3")

# Q14. Login Password
correct_password = "python123"
password = input("Enter password: ")
if password == correct_password:
    print("Login Successful")
else:
    print("Invalid Password")

# Q15. Username Check
username = input("Enter username: ")
if username == "admin":
    print("Welcome Admin")
else:
    print("Invalid Username")

# Q16. Greater Between Two Numbers
a = int(input("Enter first integer: "))
b = int(input("Enter second integer: "))
if a > b:
    print(a)
elif b > a:
    print(b)
else:
    print("Both are Equal")

# Q17. Hot or Comfortable
temp = float(input("Enter temperature in Celsius: "))
if temp > 30:
    print("Hot")
else:
    print("Comfortable")

# Q18. Shopping Discount Eligibility
amount = float(input("Enter shopping amount: "))
if amount >= 5000:
    print("Discount Available")
else:
    print("No Discount")


# ==========================================
# Topic-3 — if-elif-else
# ==========================================

# Q19. Grade Calculator
marks = float(input("Enter marks: "))
if 90 <= marks <= 100:
    print("A")
elif 80 <= marks <= 89:
    print("B")
elif 70 <= marks <= 79:
    print("C")
elif 60 <= marks <= 69:
    print("D")
else:
    print("F")

# Q20. Temperature Category
temp = float(input("Enter temperature in Celsius: "))
if temp >= 40:
    print("Very Hot")
elif 30 <= temp <= 39:
    print("Hot")
elif 20 <= temp <= 29:
    print("Warm")
else:
    print("Cold")

# Q21. Traffic Signal
signal = input("Enter traffic signal color: ").lower()
if signal == "red":
    print("Stop")
elif signal == "yellow":
    print("Wait")
elif signal == "green":
    print("Go")
else:
    print("Invalid Signal")

# Q22. Electricity Usage Category
units = float(input("Enter electricity units: "))
if 0 <= units <= 100:
    print("Low Usage")
elif 101 <= units <= 300:
    print("Medium Usage")
elif 301 <= units <= 500:
    print("High Usage")
else:
    print("Very High Usage")

# Q23. Movie Ticket Category
age = int(input("Enter age: "))
if age < 5:
    print("Free Ticket")
elif 5 <= age <= 12:
    print("Child Ticket")
elif 13 <= age <= 59:
    print("Regular Ticket")
else:
    print("Senior Ticket")

# Q24. BMI Category
bmi = float(input("Enter BMI: "))
if bmi < 18.5:
    print("Underweight")
elif 18.5 <= bmi <= 24.9:
    print("Normal")
elif 25 <= bmi <= 29.9:
    print("Overweight")
else:
    print("Obese")

# Q25. Month Days
month = int(input("Enter month number: "))
if month in [1, 3, 5, 7, 8, 10, 12]:
    print("31 Days")
elif month in [4, 6, 9, 11]:
    print("30 Days")
elif month == 2:
    print("28 or 29 Days")
else:
    print("Invalid Month")

# Q26. Simple Calculator
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")
if op == "+":
    print(num1 + num2)
elif op == "-":
    print(num1 - num2)
elif op == "*":
    print(num1 * num2)
elif op == "/":
    print(num1 / num2)
else:
    print("Invalid Operator")

# Q27. Day Number
day = int(input("Enter day number (1-7): "))
if day == 1:
    print("Monday")
elif day == 2:
    print("Tuesday")
elif day == 3:
    print("Wednesday")
elif day == 4:
    print("Thursday")
elif day == 5:
    print("Friday")
elif day == 6:
    print("Saturday")
elif day == 7:
    print("Sunday")
else:
    print("Invalid Day")

# Q28. Performance Level
score = float(input("Enter score (0-100): "))
if score >= 90:
    print("Excellent")
elif 75 <= score <= 89:
    print("Very Good")
elif 60 <= score <= 74:
    print("Good")
elif 40 <= score <= 59:
    print("Average")
else:
    print("Needs Improvement")


# ==========================================
# Topic-4 — Logical Conditions
# ==========================================

# Q29. College Admission Eligibility
marks = float(input("Enter marks: "))
attendance = float(input("Enter attendance percentage: "))
if marks >= 60 and attendance >= 75:
    print("Eligible")
else:
    print("Not Eligible")

# Q30. Scholarship Eligibility
marks = float(input("Enter marks: "))
income = float(input("Enter family income: "))
if marks >= 85 or income < 300000:
    print("Scholarship Available")
else:
    print("No Scholarship")

# Q31. Weekend Check
day = input("Enter day name: ")
if day == "Saturday" or day == "Sunday":
    print("Weekend")
else:
    print("Weekday")

# Q32. Online Exam Access
username = input("Enter username: ")
password = input("Enter password: ")
if username == "student" and password == "python123":
    print("Access Granted")
else:
    print("Access Denied")

# Q33. Delivery Availability
city = input("Enter city: ")
if city == "Ahmedabad" or city == "Gandhinagar":
    print("Delivery Available")
else:
    print("Delivery Unavailable")

# Q34. Number Range Check
num = int(input("Enter an integer: "))
if 10 <= num <= 50:
    print("Inside Range")
else:
    print("Outside Range")

# Q35. Secure Transaction
amount = float(input("Enter transaction amount: "))
otp = input("Enter OTP: ")
if amount <= 50000 and otp == "1234":
    print("Transaction Approved")
else:
    print("Transaction Declined")


# ==========================================
# Topic-5 — Nested if
# ==========================================

# Q36. Login with Role
username = input("Enter username: ")
if username == "admin":
    password = input("Enter password: ")
    if password == "admin123":
        print("Login Successful")
    else:
        print("Wrong Password")
else:
    print("Invalid Username")

# Q37. Driving License Eligibility
age = int(input("Enter age: "))
if age >= 18:
    test_status = input("Enter test status (pass/fail): ")
    if test_status == "pass":
        print("License Approved")
    else:
        print("Test Not Passed")
else:
    print("Age Not Eligible")

# Q38. ATM Withdrawal
balance = float(input("Enter account balance: "))
amount = float(input("Enter withdrawal amount: "))
if amount <= balance:
    if amount % 100 == 0:
        print("Withdrawal Successful")
    else:
        print("Enter Amount in Multiples of 100")
else:
    print("Insufficient Balance")

# Q39. Exam Result with Attendance
attendance = float(input("Enter attendance percentage: "))
if attendance >= 75:
    marks = float(input("Enter marks: "))
    if marks >= 40:
        print("Pass")
    else:
        print("Fail")
else:
    print("Not Eligible Due to Attendance")

# Q40. Bank Account Verification
acc_type = input("Enter account type: ")
if acc_type == "savings":
    balance = float(input("Enter balance: "))
    if balance >= 1000:
        print("Minimum Balance Maintained")
    else:
        print("Minimum Balance Not Maintained")
else:
    print("Unsupported Account")

# Q41. Online Shopping Eligibility
amount = float(input("Enter order amount: "))
if amount >= 500:
    payment = input("Enter payment method (card/upi/etc.): ")
    if payment == "card":
        print("Card Payment Accepted")
    elif payment == "upi":
        print("UPI Payment Accepted")
    else:
        print("Unsupported Payment Method")
else:
    print("Minimum Order Amount Not Reached")

# Q42. Hostel Room Allocation
year = int(input("Enter year of study: "))
if year in [2, 3, 4]:
    attendance = float(input("Enter attendance percentage: "))
    if attendance >= 75:
        print("Room Eligible")
    else:
        print("Attendance Too Low")
else:
    print("Not Eligible by Year")

# Q43. Internet Plan Upgrade
plan = input("Enter current plan: ")
if plan == "basic":
    usage = float(input("Enter monthly usage in GB: "))
    if usage > 100:
        print("Recommend Upgrade")
    else:
        print("Basic Plan Is Sufficient")
else:
    print("Already on Higher Plan")


# ==========================================
# Topic-6 — Nested if-elif-else
# ==========================================

# Q44. Greatest of Three Numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a == b and b == c:
    print("All are Equal")
elif a == b:
    if a > c:
        print("A and B are Equal and Greatest")
    else:
        print("C is Greatest")
elif b == c:
    if b > a:
        print("B and C are Equal and Greatest")
    else:
        print("A is Greatest")
elif a == c:
    if a > b:
        print("A and C are Equal and Greatest")
    else:
        print("B is Greatest")
else:
    if a > b and a > c:
        print("A is Greatest")
    elif b > a and b > c:
        print("B is Greatest")
    else:
        print("C is Greatest")

# Q45. Student Result with Grade
attendance = float(input("Enter attendance percentage: "))
if attendance >= 75:
    marks = float(input("Enter marks: "))
    if marks >= 90:
        print("Grade A")
    elif 75 <= marks <= 89:
        print("Grade B")
    elif 60 <= marks <= 74:
        print("Grade C")
    elif 40 <= marks <= 59:
        print("Grade D")
    else:
        print("Grade F")
else:
    print("Not Eligible")

# Q46. Employee Bonus
salary = float(input("Enter salary: "))
if salary >= 30000:
    rating = int(input("Enter performance rating (1-5): "))
    if rating == 5:
        print("Bonus: 20%")
    elif rating == 4:
        print("Bonus: 15%")
    elif rating == 3:
        print("Bonus: 10%")
    else:
        print("Bonus: 5%")
else:
    print("Not Eligible for Bonus")

# Q47. Bus Ticket Category
age = int(input("Enter age: "))
if age < 5:
    print("Free")
elif 5 <= age <= 59:
    distance = float(input("Enter distance in km: "))
    if distance <= 10:
        print("Regular - Short Distance")
    else:
        print("Regular - Long Distance")
else:
    print("Senior")

# Q48. Product Purchase Validation
stock = int(input("Enter product stock: "))
if stock > 0:
    payment = input("Enter payment status: ")
    if payment == "paid":
        print("Order Confirmed")
    elif payment == "pending":
        print("Payment Pending")
    else:
        print("Invalid Payment Status")
else:
    print("Out of Stock")

# Q49. Travel Ticket Validation
age = int(input("Enter age: "))
if age < 5:
    print("Free Travel")
elif 5 <= age <= 59:
    ticket = input("Enter ticket type: ")
    if ticket == "AC":
        print("AC Ticket")
    elif ticket == "Sleeper":
        print("Sleeper Ticket")
    else:
        print("Invalid Ticket Type")
else:
    print("Senior Passenger")


# ==========================================
# Topic-7 — match-case
# ==========================================

# Q50. Basic Menu
choice = int(input("Enter menu number (1-4): "))
match choice:
    case 1:
        print("Add")
    case 2:
        print("View")
    case 3:
        print("Update")
    case 4:
        print("Delete")
    case _:
        print("Invalid Choice")

# Q51. Day Name Using match-case
day = int(input("Enter day number (1-7): "))
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Invalid Day")

# Q52. Calculator Using match-case
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /): ")
match op:
    case "+":
        print(num1 + num2)
    case "-":
        print(num1 - num2)
    case "*":
        print(num1 * num2)
    case "/":
        print(num1 / num2)
    case _:
        print("Invalid Operator")

# Q53. Traffic Signal Using match-case
signal = input("Enter traffic signal color: ")
match signal:
    case "red":
        print("Stop")
    case "yellow":
        print("Wait")
    case "green":
        print("Go")
    case _:
        print("Invalid Signal")

# Q54. Grade Message Using match-case
grade = input("Enter grade (A, B, C, D, F): ")
match grade:
    case "A":
        print("Excellent Performance")
    case "B":
        print("Very Good Performance")
    case "C":
        print("Good Performance")
    case "D":
        print("Needs Improvement")
    case "F":
        print("Failed")
    case _:
        print("Invalid Grade")

# Q55. Mobile Service Menu
code = int(input("Enter service code (1-4): "))
match code:
    case 1:
        print("Check Balance")
    case 2:
        print("Recharge")
    case 3:
        print("Data Usage")
    case 4:
        print("Customer Support")
    case _:
        print("Invalid Service")

# Q56. Month Name Using match-case
month = int(input("Enter month number (1-12): "))
match month:
    case 1:
        print("January")
    case 2:
        print("February")
    case 3:
        print("March")
    case 4:
        print("April")
    case 5:
        print("May")
    case 6:
        print("June")
    case 7:
        print("July")
    case 8:
        print("August")
    case 9:
        print("September")
    case 10:
        print("October")
    case 11:
        print("November")
    case 12:
        print("December")
    case _:
        print("Invalid Month")

# Q57. File Type Detector
ext = input("Enter file extension: ")
match ext:
    case "py":
        print("Python File")
    case "txt":
        print("Text File")
    case "pdf":
        print("PDF File")
    case "jpg":
        print("Image File")
    case _:
        print("Unknown File Type")


# ==========================================
# Topic-8 — Conditional Statements + Previous Concepts
# ==========================================

# Q58. Student ID Validation
student_id = input("Enter student ID: ")
parts = student_id.split("-")
branch = parts[2]
if branch == "CSE":
    print("CSE Student")
else:
    print("Non-CSE Student")

# Q59. Email Domain Checker
email = input("Enter email address: ")
domain = email.split("@")[1]
if domain == "gmail.com":
    print("Gmail User")
else:
    print("Other Email Provider")

# Q60. Username Generator Validation
full_name = input("Enter full name containing three words: ")
parts = full_name.split()
username = parts[0] + "." + parts[2]
if "." in username:
    print("Valid Username Format")
else:
    print("Invalid Username Format")

# Q61. Number Digit Analyzer
num = int(input("Enter a positive integer: "))
if num < 10:
    print("One Digit")
elif 10 <= num <= 99:
    print("Two Digits")
elif 100 <= num <= 999:
    print("Three Digits")
else:
    print("Four or More Digits")

# Q62. Shopping Bill Category
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))
subtotal = price * quantity

if subtotal >= 5000:
    discount_pct = 20
elif subtotal >= 2000:
    discount_pct = 10
else:
    discount_pct = 0

final_amount = subtotal - (subtotal * discount_pct / 100)
print(f"Subtotal: {subtotal}, Discount: {discount_pct}%, Final: {final_amount:.2f}")

# Q63. Electricity Bill Category
units = float(input("Enter units consumed: "))
if units <= 100:
    rate = 5
elif 101 <= units <= 300:
    rate = 7
else:
    rate = 10

bill = units * rate
print(f"Units: {units}, Rate: ₹{rate}, Bill: ₹{int(bill)}")

# Q64. ATM Menu
balance = 10000
choice = int(input("Enter choice (1-4): "))
match choice:
    case 1:
        print(f"Balance: {balance}")
    case 2:
        amount = float(input("Enter deposit amount: "))
        balance += amount
        print(f"Deposit Successful, Balance: {int(balance)}")
    case 3:
        amount = float(input("Enter withdrawal amount: "))
        if amount <= balance:
            balance -= amount
            print(f"Withdrawal Successful, Balance: {int(balance)}")
        else:
            print("Insufficient Balance")
    case 4:
        print("Exit")
    case _:
        print("Invalid Choice")

# Q65. Restaurant Ordering System
item_code = int(input("Enter item code (1-4): "))
quantity = int(input("Enter quantity: "))
match item_code:
    case 1:
        price = 250
    case 2:
        price = 150
    case 3:
        price = 200
    case 4:
        price = 120
    case _:
        price = 0

total = price * quantity
if total >= 500:
    discount = total * 0.10
else:
    discount = 0.0

final = total - discount
print(f"Total: {total}, Discount: {discount:.2f}, Final: {final:.2f}")

# Q66. Exam Result Analyzer
m1 = float(input("Enter marks 1: "))
m2 = float(input("Enter marks 2: "))
m3 = float(input("Enter marks 3: "))
attendance = float(input("Enter attendance percentage: "))

if attendance >= 75:
    total = m1 + m2 + m3
    avg = total / 3
    if avg >= 90:
        print("Outstanding")
    elif 75 <= avg <= 89:
        print("Very Good")
    elif 60 <= avg <= 74:
        print("Good")
    elif 40 <= avg <= 59:
        print("Pass")
    else:
        print("Fail")
else:
    print("Not Eligible")

# Q67. Cab Fare Calculator
distance = float(input("Enter distance in km: "))
ride_type = input("Enter ride type (normal/premium): ")

match ride_type:
    case "normal":
        fare = distance * 15
    case "premium":
        fare = distance * 25
    case _:
        fare = 0

if distance > 20:
    fare += fare * 0.10

print(f"Fare: {fare:.2f}")

# Q68. College Admission System
score = float(input("Enter entrance score: "))
percentage = float(input("Enter 12th percentage: "))
category = input("Enter category (general/obc/sc): ")

match category:
    case "general":
        if score >= 80 and percentage >= 75:
            print("Admission Eligible")
        else:
            print("Admission Not Eligible")
    case "obc":
        if score >= 70 and percentage >= 70:
            print("Admission Eligible")
        else:
            print("Admission Not Eligible")
    case "sc":
        if score >= 60 and percentage >= 60:
            print("Admission Eligible")
        else:
            print("Admission Not Eligible")
    case _:
        print("Admission Not Eligible")


# ==========================================
# Topic-9 — Debugging Conditional Programs
# ==========================================

# Q69. Debug the Condition
# Reason: input() returns string, so we must convert it to int() before checking `>= 18`.
age = int(input("Enter age: "))
if age >= 18:
    print("Eligible")
else:
    print("Not Eligible")

# Q70. Debug the Nested Condition
# Reason: An else block was missing inside `if marks >= 40` to catch marks between 40 and 74.
marks = int(input("Enter marks: "))
if marks >= 40:
    if marks >= 90:
        print("A")
    elif marks >= 75:
        print("B")
    else:
        print("Pass")
else:
    print("Fail")


# ==========================================
# Topic-10 — Output Predictions (Written Answers)
# ==========================================

"""
Q71. Condition Order Prediction:
Output for 85: Pass
Explanation: Python evaluates conditions sequentially from top to bottom. Since `85 >= 40` is True, it prints "Pass" and skips all remaining elif/else blocks.

Q72. Correct the Condition Order Prediction:
Outputs:
- 95 -> A
- 85 -> B
- 50 -> Pass
- 30 -> Fail
Explanation: Order matters in if-elif structures. Checking the highest threshold (>= 90) first ensures larger numbers hit their specific grade instead of matching broader conditions lower down.

Q73. Nested if Execution Flow Prediction:
- age = 20, has_id = True  -> Entry Allowed
- age = 20, has_id = False -> ID Required
- age = 16, has_id = True  -> Underage

Q74. match-case and Default Case Prediction:
Outputs:
- 1 -> Add
- 3 -> Delete
- 5 -> Invalid Choice
Explanation: `case _` serves as the default wildcard pattern that executes when no other explicit case matches.

Q75. Final Execution Challenge Prediction:
Outputs:
- 82 80 -> Grade B
- 92 80 -> Grade A
- 55 80 -> Pass
- 92 60 -> Not Eligible
One-sentence explanation: The attendance condition (`attendance >= 75`) is checked first because it acts as a primary prerequisite before evaluating any mark-based grades.
"""