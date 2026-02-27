# String
name = "Anushka"
print(name)
print(name + " College")
print(name.upper())      # Convert to uppercase
print(name.lower())      # Convert to lowercase
print(len(name))         # Length of string
print(name * 2)            # Repetition
print(name[0])           # First character
print(name[0:4])          #Slicing

# Boolean
x = 10
y = 5

print(x > y)   # True
print(x < y)   # False

#List
numbers = [10, 20, 30, 40]
print(numbers[0])     # First element
print(len(numbers))   # Length
numbers.append(50)    # Add element
numbers.remove(20)    # Remove element
print(numbers)

# Tuple
data = (1, 2, 3)
print(data[1])

#Dictionary
student = {
    "name": "A",
    "age": 20,
    "cgpa": 8.5
}
print(student.keys())       # Get all keys
print(student.values())     # Get all values
student["cgpa"] = 9.0       # Update value
student["branch"] = "CSE"   # Add new key



# Type Checking
x = 10
y = "Hello"
print(type(x))
print(type(y))