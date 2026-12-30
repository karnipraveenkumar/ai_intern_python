# employees=["praveen","jagadeesh","hari","lokesh"]
# result=iter(employees)
# print(result)
# print(next(result))
# print(next(result))
# print(next(result))
# print(next(result))
# employees.append("kumar")
# print(next(result))
# print(next(result,"iteration completed"))

#========================================================================================================================

# employees=["sri ram","ramu","raju","abhi","lokesh"]
# result=iter(employees)
# while True:
#     try:
#         employee=next(result)
#         print(employee)
#     except StopIteration:
#         break

#================================================================================

# Employees = ("Praveen", "Rahul", "Kishore")
# employees=list(Employees)
# emp_iterator = iter(employees)
# print(next(emp_iterator))
# print(next(emp_iterator))
# print(next(emp_iterator))


#=====================================================================================

# Employees = ("Praveen", "Rahul", "Kishore")
# employees=list(Employees)
# emp_iterator = iter(employees)
# print(next(emp_iterator))
# print(next(emp_iterator))
# print(next(emp_iterator))
# print(next(emp_iterator,"iteration completed"))

#==========================================================================================

# numbers = []
# while True:
#     try:
#         num = iter(numbers)

#         print(next(num))
#         print(next(num))
#         print(next(num))
#         print(next(num))
#     except StopIteration:
#         break

#====================================================================================================

# marks = [85, 90, 75, 60, 95]
# mark_iterator = iter(marks)
# while True:
#     try:
#         mark = next(mark_iterator)
#         print("Student mark:", mark)
#     except StopIteration:
#         break
# for mark in marks:
#     print(mark)

#=====================================================================================================

# skills = {"Python", "SQL", "PySpark", "Databricks","python","Python","SQL"}

# skill = iter(skills)
# while True:
#     try:
#         print(next(skill))
#         print(next(skill))
#         print(next(skill))
#         print(next(skill))
#         print(next(skill))
#         print(next(skill))
#         print(next(skill))
#     except StopIteration:
#         break

#=============================================================================================================

# skills = {"Python", "SQL", "PySpark", "Databricks"}
# skill_iterator = iter(skills)
# for skill in skill_iterator:
#     print(skill)

#===============================================================================================================

# employees = {
#     "Praveen": 45000,
#     "Rahul": 35000,
#     "Kishore": 55000
# }
# emp = iter(employees)
# print(next(emp))
# print(next(emp))
# print(next(emp))

# emp=iter(employees.items())
# print(next(emp))
# print(next(emp))
# print(next(emp))

#==============================================================================================================

# payments = [500, 1000, 0, 2500, -100]

# payment_iterator = iter(payments)

# for amount in iter(payments):

#     if amount > 0:
#         print(amount, "Payment successful")
#     else:
#         print(amount, "Invalid payment")

#==========================================================================================================

# numbers = [10, 20, 30]
# it = iter(numbers)
# print(it.__iter__())
# print(it.__next__())
# print(it.__next__())

#===========================================================================================================

# logs = [
#     "Application started",
#     "User logged in",
#     "Data loaded",
#     "Error occurred",
#     "Application stopped"
# ]
# log_iterator = iter(logs)

# while True:
#     try:
#         log = next(log_iterator)

#         if "Error" in log:
#             print("ALERT:", log)
#         else:
#             print("LOG:", log)
#     except StopIteration:
#         print("Log processing completed")
#         break

#============================================================================================================


# names = ["Rahul", "Ravi", "Krishna"]
# salaries = [25000, 30000, 40000]
# it = iter(zip(names, salaries))      #zip() automatically creates an iterator. You don't need to explicitly use iter().
# print(next(it))
# print(next(it))
# print(next(it))


#==================================================================================================================

