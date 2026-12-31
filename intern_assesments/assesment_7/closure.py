# def make_greeter(greeting_word):      # Outer function (packs the lunchbox)
#     def say_hi(name):                 # Inner function (carries the lunchbox)
#         print(f"{greeting_word}, {name}!")
#     return say_hi                     # Returns the inner function
 
# morning_hi = make_greeter("Good morning")
# evening_hi = make_greeter("Good evening")
 
# morning_hi("Prasanna")   # Good morning, Prasanna!
# evening_hi("Harshitha")  # Good evening, Harshitha!

#============================================================================================================================

#basic code:

# def outer():
#     message = "Hello Python"
#     def inner():
#         print(message)
#     return inner
# result = outer()
# result()

#================================================================================================================

# salary calculator for different departments.

# def salary_calculator(bonus):
#     def calculate(salary):
#         total = salary + bonus
#         print("Total Salary:", total)
#     return calculate

# it_employee = salary_calculator(5000)
# hr_employee = salary_calculator(3000)
# it_employee(30000)
# hr_employee(25000)

#===============================================================================================================

#Count how many times a function is called.

# def counter():
#     count = 0
#     def increment():
#         nonlocal count
#         count += 1
#         print("Function called:", count)
#     return increment
# result = counter()
# result()
# result()
# result()

#=================================================================================================================

#closure with multiple variables:

# def employee_details(name, department):
#     def display(salary):
#         print("Employee:", name)
#         print("Department:", department)
#         print("Salary:", salary)

#     return display
# emp1 = employee_details("Praveen", "Data Engineering")
# emp1(35000)
#==================================================================================================================
