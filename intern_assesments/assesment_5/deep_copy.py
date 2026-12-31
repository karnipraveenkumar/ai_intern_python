# # Original list with a nested list inside it
# original = [1, 2, [3, 4]]
 
# # 1. Shallow Copy
# shallow = copy.copy(original)      # same as original.copy()
# shallow.append(99)                 # top-level change -> safe!
# shallow[2].append(5)               # nested change -> affects original!
 
# print("Original after shallow:", original)  # [1, 2, [3, 4, 5]]  (inner list changed!)
# print("Shallow:               ", shallow)   # [1, 2, [3, 4, 5], 99]
 
# # 2. Deep Copy
# deep = copy.deepcopy(original)
# deep[2].append(100)                # nested change -> safe!
 
# print("Original after deep:   ", original)  # [1, 2, [3, 4, 5]]  (untouched!)
# print("Deep:                  ", deep)      # [1, 2, [3, 4, 5, 100]]

#====================================================================================================================

# import copy
# orders = [
#     ["Praveen", 2000],
#     ["Rahul", 3000]
# ]
# deep = copy.deepcopy(orders)
# deep[0][1] = 5000
# print("Original:", orders)
# print("Deep:", deep)

#==============================================================================================================

# import copy

# original = [[10, 20], [30, 40]]

# new_list = copy.deepcopy(original)

# # Modify outer list
# new_list.append([50, 60])

# # Modify inner list
# new_list[0].append(100)

# print("Original:", original)
# print("New List:", new_list)

#==============================================================================================================

# import copy

# cart = [
#     {"product": "Laptop", "price": 50000},
#     {"product": "Mobile", "price": 20000}
# ]
# discount_cart = copy.deepcopy(cart)
# # Apply discount
# discount_cart[0]["price"] = 45000
# # Add another product
# discount_cart.append(
#     {"product": "Mouse", "price": 500}
# )
# print("Original Cart:", cart)
# print("Discount Cart:", discount_cart)

#===============================================================================================================

# import copy

# employees = [
#     {
#         "id": 101,
#         "name": "Praveen",
#         "skills": ["Python", "SQL"]
#     },
#     {
#         "id": 102,
#         "name": "Rahul",
#         "skills": ["Java", "AWS"]
#     }
# ]
# updated_employees = copy.deepcopy(employees)

# # Add new skill
# updated_employees[0]["skills"].append("PySpark")

# # Update employee name
# updated_employees[1]["name"] = "Rahul Kumar"

# print("Original Employees:", employees)
# print("Updated Employees:", updated_employees)

#===============================================================================================================

# import copy

# source_data = [
#     {"id": 1, "name": "Praveen", "status": "active"},
#     {"id": 2, "name": "Rahul", "status": "inactive"}
# ]
# staging_data = copy.deepcopy(source_data)
# # Perform transformations
# staging_data[0]["status"] = "verified"
# staging_data[1]["status"] = "verified"
# # Add a new customer
# staging_data.append(
#     {"id": 3, "name": "Kiran", "status": "active"}
# )
# print("Source Data:", source_data)
# print("Staging Data:", staging_data)

#===================================================================================================================
