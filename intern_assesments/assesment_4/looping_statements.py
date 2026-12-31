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