num= int(input("Enter a number:"))
num2=int(input("Enter another number:"))
try:
   print(num/num2)
except ZeroDivisionError:
    print("Cannot divide by zero!")
finally:
    print("This block will always execute.")