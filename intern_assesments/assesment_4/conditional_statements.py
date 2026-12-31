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