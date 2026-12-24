## conditional statements:
#=======================================================================================================
# balance=10000
# withdraw=int(input("enter the money:"))
# if withdraw<=balance:
#     withdraw_balance=balance-withdraw
#     print("remaining balance is:",withdraw_balance)
# else:
#     print("insufficient balance")
#============================================================================================================
#                                            ATM internal workflow
# amount=50000
# pin=9391
# user_pin=int(input("enter the pin:"))
# if user_pin==pin:
#     print("1.withdraw")
#     print("2,deposite")
#     print("3.balance")
#     choice=int(input("enter the choice:"))
#     if choice==1:
#         withdraw=int(input("enter the money:"))
#         if withdraw<=0:
#             print("invalid amount")
#         elif withdraw<=amount:
#             amount=amount-withdraw
#             print("withdraw succesfull")
#             print("remaining balance:",amount)
#         else:
#             print("insufficient balance")
#     elif choice==2:
#         deposite=int(input("enter the amount:"))
#         if deposite<=0:
#             print("invalid amount")
#         elif deposite>=0:
#             amount+=deposite
#             print("deposite successfully")
#             print("remaining balance:",amount)
#         else:
#             print("Invalid deposit amount")
#     elif choice==3:
#         print("availabale balance:",amount)
#     else:
#          print("invalid choice")
# else:("invalid pin")

#===============================================================================================================
#                                                VOTE eligibility
# age=int(input("enter the age:"))
# if age>=18:
#     print("eligible to vote")
# else:
#     print("not eligible to vote")

#================================================================================================================
#                                                 Employee attendance system
# arrived_time=int(input("enter the time:"))
# if arrived_time<0 or arrived_time>23:
#     print("invalid time")
# elif arrived_time<=9:
#     print("on time")
# else:
#     print("late arrival")

#=================================================================================================================

# arrived_time=(input("enter the time:"))
# hour,minute=arrived_time.split(":")
# hour=int(hour)
# minute=int(minute)
# if hour<9 or(hour==9 and minute==30):
#     print("on time")
# else:
#     print("late arrival")


#======================================================================================================================
#                                         Mobile battery monitoring
# battery_power=int(input("enter the battery power:"))
# if battery_power<0 and battery_power>100:
#     print("invalid power")
# elif battery_power==100:
#     print("fully charged")
# elif battery_power>=51 and battery_power<=99:
#     print("battery good")
# elif battery_power>=21 and battery_power<=50:
#     print("battery normal")
# else:
#     print("please charge your mobile") 

#=================================================================================================================
#                                          Student grading system
# marks=int(input("enter the marks:"))
# if marks<=0 and marks>=100:
#     print("invalid marks")
# elif marks>=90 and marks<=100:
#     print("grade:A")
# elif marks>=75 and marks<=89:
#     print("grade:B")
# elif marks>=60 and marks<=74:
#     print("grade:C")
# elif marks>=35 and marks<=59:
#     print("grade:D")
# else:
#     print("Fail")

#===================================================================================================================
#                                        Online shopping discount

# amount = float(input("Enter purchase amount: "))
# if amount >= 5000:
#     discount = amount * 20 / 100
# elif amount >= 3000:
#     discount = amount * 10 / 100
# elif amount >= 1000:
#     discount = amount * 5 / 100
# else:
#     discount = 0
# final_amount = amount - discount
# print("Discount:", discount)
# print("Final amount:", final_amount)

#=================================================================================================================
#Nested if
# What is nested if?
# When we write one if statement inside another if statement, it is called a nested if.
# The inner condition is checked only when the outer condition is true.

#syntax:
# if condition1:
#     if condition2:
#         print("Both conditions are true")
#     else:
#         print("Second condition is false")
# else:
#     print("First condition is false")


#=================================================================================================================
#                                              ATM withdrawal
# balance = 50000
# pin = 9391
# user_pin = int(input("Enter your PIN: "))
# if user_pin == pin:
#     withdraw = int(input("Enter withdrawal amount: "))
#     if withdraw > 0 and withdraw <= balance:
#         balance = balance - withdraw
#         print("Withdrawal successful")
#         print("Remaining balance:", balance)
#     else:
#         print("Invalid amount or insufficient balance")
# else:
#     print("Incorrect PIN")

#=================================================================================================================
#                                             Interview selection
# technical_marks = int(input("Enter technical marks: "))
# communication_marks = int(input("Enter communication marks: "))
# if technical_marks >= 70:
#     if communication_marks >= 60:
#         print("Candidate selected")
#     else:
#         print("Improve communication skills")
# else:
#     print("Technical round not cleared")
#================================================================================================================
#Short-hand if
#Short-hand if allows us to write a simple if statement in a single line instead of writing multiple lines.
#Normal if

#age = 25
# if age >= 18:
#     print("Eligible to vote")

#Short-hand if
# age = int(input("enter the age:"))
# if age >= 18: print("Eligible to vote")

#=================================================================================================================
#                                             What is a ternary operator


# A ternary operator is a short way of writing a simple if-else statement in a single line.
# It evaluates a condition and returns one value if the condition is True and another value if the condition is False.
# It is called a ternary operator because it contains three operands:
# - Value if True
# - Condition
# - Value if False

# syntax:
# variable = value_if_true if condition else value_if_false

#examples:

# normal if else statements:
# age = 20

# if age >= 18:
#     result = "Eligible"
# else:
#     result = "Not eligible"

# print(result)

#Using ternary operator:
# age = 20
# result = "Eligible" if age >= 18 else "Not eligible"
# print(result)

# num = int(input("Enter a number: "))
# result = "Even" if num % 2 == 0 else "Odd"
# print(result)

# Largest of two numbers:
# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# largest = a if a >= b else b
# print("Largest number:", largest)
#==================================================================================================================
#                                        Looping Statements
#================================================================================================================

#A for loop is used to iterate over an iterable object, such as a list, tuple, string, set, dictionary or range.
# for variable in iterable:
#     statements
# - for — Python keyword used to start the loop.
# - variable — Holds the current element during each iteration.
# - in — Used to iterate over the iterable in this syntax.
# - iterable — Collection or object that provides elements one by one.
# - : — Indicates the beginning of the loop block.

# example_1:
# students = ["Praveen", "Ashok", "Hari"]
# for student in students:
#     print(student)

# example_2
# name = "Python"
# for character in name:
#     print(character)

# example_3
# skills = {"Python", "SQL", "Python", "PySpark"}
# for skill in skills:
#     print(skill)

#
# employee = {
#     "name": "Praveen",
#     "salary": 30000,
#     "department": "IT"
# }
# for key, value in employee.items():
#     print(key, ":", value)

#=================================================================================================================
#                                           For loop with range(start, stop, step)

# for i in range(5):
#     print(i)

# for i in range(1,6): 
#     print(i)

# for i in range(2,11,2):
#     print(i)

# for i in range(5,0,-1):
#     print(i)

#==================================================================================================================
#                                            Real-time use cases of for loop

#ex_1:Calculate shopping cart total
# prices=[100,200,300,400,500]
# total=0
# for amount in prices:
#     total+=amount
# print("total amount is:",total)

#ex_2:calculating salaries
# salaries = [20000, 30000, 40000]
# for salary in salaries:
#     new_salary = salary + salary * 0.10
#     print("Updated salary:", new_salary)

#ex_3:Data quality validation
# emp_ids = [101, 102, None, 104, None]
# for emp_id in emp_ids:
#     if emp_id is None:
#         print("Invalid record")
#     else:
#         print("Valid record:", emp_id)

# ex_4: multiplication table
# num = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(num, "x", i, "=", num * i)

# ex_5: using dict
# employee = {
#     "name": "Praveen",
#     "department": "IT",
#     "salary": 30000
# }
# for key in employee:
#     print(key)

# for key in employee.keys():
#     print(key)

# for value in employee.values():
#     print(value)

# for key, value in employee.items():
#     print(key, ":", value)

# ex_6: integer
# num = 12345
# for digit in num:   # here int object is not iterable.if we get each digit we convert num into string then we iterate this we can get each element
#     print(digit)

#===============================================================================================================
#                                       For loop with conditional statements

#We can use if, if-else, if-elif-else and nested conditions inside a for loop.

# for loop using if statement:
# for num in range(1, 11):
#     if num % 2 == 0:
#         print(num)

#for loop with if else 
# numbers = [10, 15, 20, 25]
# for num in numbers:
#     if num % 2 == 0:
#         print("Even:",num)
#     else:
#         print("Odd:",num)

#for loop with if  elif else
# marks = [95, 80, 65, 40, 25]
# for mark in marks:
#     if mark >= 90:
#         print(mark, "Grade A")
#     elif mark >= 75:
#         print(mark, "Grade B")
#     elif mark >= 35:
#         print(mark, "Grade C")
#     else:
#         print(mark, "Fail") 

# for loop with ternory operator
# numbers = [10, 15, 20, 25]
# for num in numbers:
#     result = "Even" if num % 2 == 0 else "Odd"
#     print(num, result)

# for loop with else

# products = ["Laptop", "Mobile", "TV"]
# search = input("Enter product name: ")
# for product in products:
#     if product == search:
#         print("Product available")
#         break
# else:
#     print("Product not available")

#=================================================================================================================
#                                          Loop control statements

#Python provides break, continue and pass to control or define the execution of a loop body.
# A. break
# Terminates the entire current loop immediately.
#Once the employee is found, there is no need to search the remaining employees.

# A. break
# employees = ["Praveen", "Ashok", "Hari", "Kiran"]
# name = input("Enter employee name: ")
# for employee in employees:
#     if employee == name:
#         print("Employee found:", employee)
#         break

# B. continue
# Skips the current iteration and moves to the next iteration.

# attendance = ["Present", "Absent", "Present", "Absent"]
# for status in attendance:
#     if status == "Absent":
#         continue
#     print("Process attendance:", status)

# records = [101, None, 103, None, 105]
# for record in records:
#     if record is None:
#         continue
#     print("Processing:", record)

#C. pass
# Does nothing. It is used as a placeholder when a block of code is not yet implemented.

# for num in range(1, 6):
#     if num == 3:
#         pass
#     print(num)
#=================================================================================================================
#                                          nested for loops
# 
# for i in range(1, 4):
#     for j in range(1, 4):
#         print(i, j)

#
# for i in range(1, 6):
#     for j in range(i):
#         print("*", end=" ")
#     print()

# n=5
# for i in range(n):
#     for j in range(n-i-1):
#         print(" ",end=" ")
#     for k in range(i+1):
#         print("*",end=" ")
#     print()

#================================================================================================================
#                                                 while loop

# while loop:
# A while loop is a control flow statement that repeatedly executes a block of code as long as a given condition is True.
# Once the condition becomes False, the loop terminates.
#For example, in an ATM application, we can repeatedly ask the customer to enter a PIN until they enter the correct PIN or reach the maximum number of attempts.
#syntax:
# initialization
# while condition:
#     statements
#     update

# i = 1
# while i <= 5:
#     print(i)
#     i += 1

# i = 10
# while i >= 1:
#     print(i)
#     i -= 1   #it gives the numbers in reverse order

# i = 2
# while i <= 20:
#     print(i)
#     i += 2  #it give the even numbers

# while using different data types:
# name = "Python"
# i = 0
# while i < len(name):
#     print(name[i])
#     i += 1

# employees = ["Praveen", "Ashok", "Hari"]
# i = 0
# while i < len(employees):
#     print(employees[i])
#     i += 1

# departments = ("IT", "HR", "Finance")
# i = 0  
# while i < len(departments):
#     print(departments[i])
#     i += 1

# skills = {"Python", "SQL", "PySpark","databricks"}
# skills = list(skills)
# i = 0
# while i < len(skills):
#     print(skills[i])
#     i += 1
# print(skills)

# employee = {
#     "name": "Praveen",
#     "salary": 30000,
#     "department": "IT"
# }
# keys = list(employee.keys())
# i = 0
# while i < len(keys):
#     key = keys[i]
#     print(key, ":", employee[key])
#     i += 1

#====================================================================================================================
#                                     While loop with conditional statements


# i = 1
# while i <= 10:
#     if i % 2 == 0:
#         print(i)
#     i += 1

# i = 1
# while i <= 5:
#     if i % 2 == 0:
#         print(i, "Even")
#     else:
#         print(i, "Odd")
#     i += 1

# marks = [95, 80, 65, 25]
# i = 0
# while i < len(marks):
#     if marks[i] >= 90:
#         print("Grade A")
#     elif marks[i] >= 75:
#         print("Grade B")
#     elif marks[i] >= 35:
#         print("Grade C")
#     else:
#         print("Fail")
#     i += 1

#=========================================================================================================================
#                                                Dictionary
# A dictionary is a built-in Python data type used to store data in the form of key-value pairs.
# In simple words:
# Key: Identifies the data.
# Value: Stores the actual information.

# student = {
#     "name": "Praveen",
#     "age": 22,
#     "course": "Python",
#     "marks": 85
# }
# print(student)

# we use dictionaries imagine you are developing a student mnagement system:
# you need to store:
# 1.student NameError
# 2.student id
# 3.age
# 4.email
# 5.Course
# 6.marks
# You could use separate variables:
# name = "Praveen"
# age = 22
# email = "praveen@gmail.com"
# course = "Python"
# marks = 85
# But managing many students using separate variables becomes difficult.
# Instead, use a dictionary:
# student = {
#     "name": "Praveen",
#     "age": 22,
#     "email": "praveen@gmail.com",
#     "course": "Python",
#     "marks": 85
# }
# Now all student information is stored in one variable.

# employee = {
#     "name": "Praveen",
#     "age": 22,
#     "salary": 25000.50,
#     "skills": ["Python", "SQL"],
#     "is_active": True
# }
# employee["skills"].append("pyspark")
# employee["skills"].extend(["sql","pandas"])
# print(employee.get("exp",2))
# print(employee["exp"])
# employee["location"]="hyd"
# print(employee.keys())
# print(employee.items())
# employee["salary"]=50000
# print(employee.items())

# result=employee.pop("location")
# print(result)
# print(employee)

# print(employee.popitem())     # when u want to remove the most resently inserted entry
# print(employee)           # removes and returns the last inserted key:value pair


# student={
#     "name":"ashok",
#     "age":"25"
# }
# print(list(student))

# student.update({
    # "course":"python",
    # "age":24
# })
# print(student)
# student.setdefault("course","pyspark")
# print(student)

# nested dict:
# employees = {
#     "emp1": {
#         "name": "Praveen",
#         "age": 22,
#         "salary": 25000
#     },
#     "emp2": {
#         "name": "Rahul",
#         "age": 24,
#         "salary": 30000
#     }
# }
# print(employees["emp1"]["name"])
# print(employees["emp2"]["salary"])

#=================================================================================================================
#                                            *args and **kwargs

# def addition(a, b):          # this is the normal function
#     return a + b
# print(addition(10, 20))


# def numbers(*args):
#     print(args)
#     print(type(args))
# numbers(10, 20, 30, 40)


# def addition(*args):
#     total = 0
#     for num in args:
#         total = total + num
#     return total
# print(addition(10, 20))
# print(addition(10, 20, 30))
# print(addition(10, 20, 30, 40, 50))


# def numbers(*args):
#     print(args[0])
#     print(args[-1])
#     print(args[1:3])
# numbers(10, 20, 30, 40, 50)


# def shopping_bill(*prices):
#     total = sum(prices)
#     print("Total bill:", total)
# shopping_bill(500, 1000)
# shopping_bill(500, 1000, 1500, 2000)



# def register_employee(name, *skills):
#     print("Employee:", name)
#     for skill in skills:
#         print(skill)
# register_employee("Praveen", "Python", "SQL", "PySpark")
# register_employee("Rahul", "Java", "HTML")


# def student_marks(name, *marks):
#     total = sum(marks)
#     average = total / len(marks)
#     print("Student:", name)
#     print("Total:", total)
#     print("Average:", average)
# student_marks("Praveen", 80, 90, 70, 60)
# student_marks("ajay", 45, 70, 70, 60)

#=================================================================================================================
#                                           **kwargs

# def employee(**kwargs):
#     print(kwargs)
#     print(type(kwargs))
# employee(name="Praveen", age=22, salary=25000)

# def employee(**kwargs):
#     for key, value in kwargs.items():
#         print(key, ":", value)
# employee(name="Praveen", age=22, salary=25000)

# def employee(**kwargs):
#     print(kwargs["name"])
#     print(kwargs.get("salary"))
# employee(name="Praveen", age=22, salary=25000)

#===============================================================================================================
#                                            LEGB RULE

#LOCAL SCOPE
# def employee():
#     name = "Praveen"
#     salary = 25000
#     print(name)
#     print(salary)
# employee()

#ENCLOSED SCOPE:A variable defined inside an outer function and accessed inside an inner function.


# def outer():
#     department = "Data Engineering"
#     def inner():
#         print(department)
#     inner()
# outer()

# def department():
#     dept_name = "IT"
#     def employee():
#         employee_name = "Praveen"
#         print(dept_name)
#         print(employee_name)
#     employee()
# department()

#GLOBAL SCOPE:A variable declared outside all functions is called a global variable.


# company = "Google"
# def employee():
#     print(company)
# employee()
# print(company)

# company_name = "ABC Technologies"
# def employee1():
#     print(company_name)
# def employee2():
#     print(company_name)
# employee1()
# employee2()

#BUILT IN FUNCTIONS:Python already provides predefined functions and names that you can use directly.


# numbers = [10, 20, 30, 40]
# print(len(numbers))
# print(max(numbers))
# print(min(numbers))
# print(sum(numbers))

# a=["A","B","C"]
# print(sum(a))

# nums=[1,2,3,4,5,6]
# result=[i*i for i in nums if i%2!=0]
# print(result)

# names=["raju","ramu","ashok","jagadeesh"]
# name=input("enter the name:")
# for name in names:
#     print(name)
# result=["find name" for name in names if name not in names "not defined"]
# print(result)


# scores = [92, 74, 58, 35]
# grades = ["A" if score>=90 else "B" elif  ]
# for s in scores:
#     if s >= 90:
#         grades.append("A")
#     elif s >= 70:
#         grades.append("B")
#     elif s >= 50:
#         grades.append("C")
#     else:
#         grades.append("Fail")


# scores = [92, 74, 58, 35]
# grades = ["A" if s >= 90 else
#           "B" if s >= 70 else
#           "C" if s >= 50 else
#           "Fail" for s in scores]
# print(grades)


# nums = [1, 2, 3, 4, 5, 6]

# # --- Traditional Loop (4 lines) ---
# evens_sq = []
# for n in nums:
#     if n % 2 == 0:
#         evens_sq.append(n * n)

# # --- List Comprehension (1 line) ---
# evens_sq = [n * n for n in nums if n % 2 == 0]
# print(evens_sq)   # [4, 16, 36]

# # --- Dict Comprehension ---
# square_map = {n: n * n for n in nums if n % 2 == 0}
# print(square_map) # {2: 4, 4: 16, 6: 36}

# # --- Set Comprehension (auto-deduplicates!) ---
# words = ["Python", "SQL", "python", "GenAI", "sql"]
# unique_lower = {w.lower() for w in words}
# print(unique_lower) # {'python', 'sql', 'genai'}