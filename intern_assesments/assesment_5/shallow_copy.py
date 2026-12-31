# import copy
 
# # Original list with a nested list inside it
# original = [1, 2, [3, 4]]
 
# # 1. Shallow Copy
# shallow = copy.copy(original)      # same as original.copy()
# shallow.append(99)                 # top-level change -> safe!
# shallow[2].append(5)               # nested change -> affects original!

# print("Original after shallow:", original)  # [1, 2, [3, 4, 5]]  (inner list changed!)
# print("Shallow:               ", shallow)   # [1, 2, [3, 4, 5], 99]
 
#=====================================================================================================================

# import copy
# orders = [
#     ["Praveen", 2000],
#     ["Rahul", 3000]
# ]
# shallow = copy.copy(orders)
# shallow[0][1] = 5000
# print("Original:", orders)
# print("Shallow:", shallow)

#===============================================================================================================

# import copy

# cart = [
#     {"product": "Laptop", "price": 50000},
#     {"product": "Mobile", "price": 20000}
# ]

# temp_cart = copy.copy(cart)

# # Add a new product to temporary cart
# temp_cart.append({"product": "Mouse", "price": 500})

# print("Original Cart:", cart)
# print("Temporary Cart:", temp_cart)

# # Modify an existing product price
# temp_cart[0]["price"] = 45000

# print("Original Cart:", cart)
# print("Temporary Cart:", temp_cart)

#==============================================================================================================

# import copy

# employees = [
#     {"id": 101, "name": "Praveen", "skills": ["Python", "SQL"]},
#     {"id": 102, "name": "Rahul", "skills": ["Java", "AWS"]}
# ]
# backup = copy.copy(employees)
# # Add a new employee to backup
# backup.append({"id": 103, "name": "Kiran", "skills": ["PySpark"]})

# # Add a skill to existing employee
# backup[0]["skills"].append("Databricks")

# print("Original:", employees)
# print("Backup:", backup)
#==============================================================================================================

# import copy

# customers = [
#     {"customer_id": 1, "name": "Praveen", "status": "Active"},
#     {"customer_id": 2, "name": "Rahul", "status": "Inactive"}
# ]

# staging_data = copy.copy(customers)

# # Add a new customer
# staging_data.append(
#     {"customer_id": 3, "name": "Kiran", "status": "Active"}
# )

# # Update existing customer
# staging_data[0]["status"] = "Verified"

# print("Source Data:", customers)
# print("Staging Data:", staging_data)