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