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

# Employee data cleaning

# employees = [
#     {"id": 101, "name": "Rahul", "salary": 25000},
#     {"id": 102, "name": "Ravi", "salary": 30000},
#     {"id": 103, "name": None, "salary": 40000},
#     {"id": 101, "name": "Rahul", "salary": 25000},
#     {"id": 104, "name": "Krishna", "salary": None},
#     {"id": 105, "name": "Praveen", "salary": 50000}
# ]

# records = iter(employees)

# seen_ids = set()
# valid_records = []

# for employee in records:

#     # 1. Check NULL values
#     if (
#         employee["id"] is None
#         or employee["name"] is None
#         or employee["salary"] is None
#     ):
#         print("NULL record:", employee)
#         continue

#     # 2. Check empty employee name
#     if employee["name"].strip() == "":
#         print("Empty name:", employee)
#         continue

#     # 3. Check duplicate employee ID
#     if employee["id"] in seen_ids:
#         print("Duplicate record:", employee)
#         continue

#     # 4. Check invalid salary
#     if employee["salary"] < 0:
#         print("Invalid salary:", employee)
#         continue

#     # 5. Store valid employee ID
#     seen_ids.add(employee["id"])

#     # 6. Process valid record
#     valid_records.append(employee)

# print("\nCleaned employee records:")

# for employee in valid_records:
#     print(employee)
#==============================================================================================================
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

                                     #methods


# numbers = [10, 20, 30]
# print(type(map(lambda x: x * 2, numbers)))

# print(type(filter(lambda x: x > 10, numbers)))

# print(type(sorted(numbers)))

# print(type(reversed(numbers)))

# print(type(numbers.sort()))

#================================================================================================================

# prices = [100, 800, 300, 1200, 600, 200]
# # Filter prices above 500
# filtered = filter(lambda x: x > 500, prices)

# # Apply 18% GST
# gst_prices = map(lambda x: x * 1.18, filtered)

# # Sort prices
# result = sorted(gst_prices)

# print(result)

#==============================================================================================================

# map = Change the data

# prices = [100, 200, 300]
# it = map(lambda price: price * 1.18, prices)
# print(next(it))
# print(next(it))
# print(next(it))

#=============================================================================================================

# salaries = [25000, 30000, 40000, 50000]
# new_salaries = map(lambda salary: salary * 1.10,salaries)
# print(list(new_salaries))

#===============================================================================================================

# filter = Select the data


# employees = {
#     "Rahul": 25000,
#     "Ravi": 45000,
#     "Krishna": 60000,
#     "Praveen": 35000
# }
# result = filter(lambda employee: employee[1] > 30000,employees.items())
# print(list(result))

#=============================================================================================================

# marks = [90, 35, 28, 75, 20, 65]
# passed = filter(lambda mark: mark >= 35, marks)
# failed = filter(lambda mark: mark < 35, marks)
# print("Passed:", list(passed))
# print("Failed:", list(failed))

#==============================================================================================================

# employees = [
#     ("Rahul", 25000),
#     ("Ravi", 45000),
#     ("Krishna", 35000),
#     ("Praveen", 50000)
# ]
# employees.sort(key=lambda emp: emp[1])
# print(employees)

#==============================================================================================================

# numbers = [50, 10, 40, 20, 30]
# result = sorted(numbers)
# print(result)
# print(numbers)

#==============================================================================================================

# numbers = [10, 20, 30, 40, 50]
# result = reversed(numbers)
# print(next(result))
# print(next(result))
# print(next(result))

#====================================================================================================================

#Latest transactions first

# transactions = [
#     "Payment 1001",
#     "Payment 1002",
#     "Payment 1003",
#     "Payment 1004"
# ]
# latest_first = reversed(transactions)
# for transaction in latest_first:
#     print(transaction)

#================================================================================================================

#stopping condition

# numbers = iter([10, 20, 30, 0])
# def get_number():
#     return next(numbers)
# it = iter(get_number, 0)
# for value in it:
#     print(value)

#=============================================================================================================

