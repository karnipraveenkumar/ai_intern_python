#                                            *args and **kwargs

# def addition(a, b):          # this is the normal function
#     return a + b
# print(addition(10, 20))


# def numbers(*args):
#     print(args)
#     print(type(args))
# numbers(10, 20, 30, 40)

#===========================================================================================================

# def addition(*args):
#     total = 0
#     for num in args:
#         total = total + num
#     return total
# print(addition(10, 20))
# print(addition(10, 20, 30))
# print(addition(10, 20, 30, 40, 50))

#===========================================================================================================

# def numbers(*args):
#     print(args[0])
#     print(args[-1])
#     print(args[1:3])
# numbers(10, 20, 30, 40, 50)

#=========================================================================================================

# def shopping_bill(*prices):
#     total = sum(prices)
#     print("Total bill:", total)
# shopping_bill(500, 1000)
# shopping_bill(500, 1000, 1500, 2000)

#=================================================================================================================

# def register_employee(name, *skills):
#     print("Employee:", name)
#     for skill in skills:
#         print(skill)
# register_employee("Praveen", "Python", "SQL", "PySpark")
# register_employee("Rahul", "Java", "HTML")

#=========================================================================================================

# def student_marks(name, *marks):
#     total = sum(marks)
#     average = total / len(marks)
#     print("Student:", name)
#     print("Total:", total)
#     print("Average:", average)
# student_marks("Praveen", 80, 90, 70, 60)
# student_marks("ajay", 45, 70, 70, 60)
#========================================================================================================

# def calculate_salary(basic_salary, *allowances):
#     total_allowances = 0
#     for amount in allowances:
#         total_allowances += amount
#     final_salary = basic_salary + total_allowances
#     print("Basic Salary:", basic_salary)
#     print("Total Allowances:", total_allowances)
#     print("Final Salary:", final_salary)

# calculate_salary(25000, 2000, 1500, 1000)
# calculate_salary(30000, 3000, 2000)

#==============================================================================================================
#Student marks calculation:

# def student_marks(name, *marks):
#     total = sum(marks)
#     average = total / len(marks)
#     print("Student:", name)
#     print("Marks:", marks)
#     print("Total:", total)
#     print("Average:", average)

# student_marks("Praveen", 80, 90, 85, 95)
# student_marks("Rahul", 70, 75, 80)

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

#====================================================================================================================
#employees detailes:

# def employee_details(**kwargs):
#     print(kwargs)
#     print(type(kwargs))

# employee_details(
#     name="Praveen",
#     age=23,
#     department="Data Engineering",
#     salary=30000
# )
#==============================================================================================================
#access the dict values:
# def employee_details(**kwargs):
#     print("Employee Name:", kwargs["name"])
#     print("Department:", kwargs["department"])
#     print("Salary:", kwargs["salary"])
# employee_details(
#     name="Praveen",
#     department="Data Engineering",
#     salary=30000
# )

#===================================================================================================================
#Employee management system:

# def employee_details(**kwargs):
#     for key, value in kwargs.items():
#         print(key, ":", value)
# employee_details(
#     name="Praveen",
#     age=23,
#     department="Data Engineering",
#     skills="Python, SQL, PySpark"
# )
# print("----------------")
# employee_details(
#     name="Rahul",
#     department="Testing",
#     salary=25000
# )
#==============================================================================================================