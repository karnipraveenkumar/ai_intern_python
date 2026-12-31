#                                        Set comprehension
# 1.An e-commerce website receives customer IDs multiple times. You need only unique IDs.

# customer_ids = [101, 102, 103, 101, 104, 102, 105]
# unique_ids = {id for id in customer_ids}
# print(unique_ids)

# # 2.Employees have different skills. HR wants to know all available skills without duplicates.
# # employee_skills = [
# #     "Python",
# #     "SQL",
# #     "Java",
# #     "Python",
# #     "SQL",
# #     "PySpark",
# #     "Java"
# # ]
# updated_list=[]
# # unique_skills = {skill for skill in employee_skills}
# # print(unique_skills)

# 3.You receive customer data containing empty values. You want to keep only valid records.
# customers = {
#     "name": "Praveen",
#     "email": "praveen@gmail.com",
#     "phone": "",
#     "city": None,
#     "age": 22
# }
# clean_data = {
#     key: value
#     for key, value in customers.items()
#     if value is not None and value != ""
# }
# print(clean_data)


#LIST comprehension
# salaries = [25000, 35000, 45000, 20000, 60000]
# high_salaries = [salary for salary in salaries if salary > 30000]
# print(high_salaries)

# dict:

# employees = {
#     "Praveen": 25000,
#     "Rahul": 40000,
#     "Kiran": 35000,
#     "Suresh": 20000
# }
# high_salary = {
#     name: salary
#     for name, salary in employees.items()
#     if salary > 30000
# }
# print(high_salary)

# set :
# customers = [
#     "Praveen",
#     "Rahul",
#     "Praveen",
#     "Kiran",
#     "Rahul",
#     "Suresh"
# ]
# unique_customers = {name for name in customers}
# print(unique_customers)




