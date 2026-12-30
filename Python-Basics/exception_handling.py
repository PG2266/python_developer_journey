# Exception Handling

print("Exception Handling Program")

# Example 1: Zero Division Error

try:
    a = 10
    b = 0
    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero!")


# Example 2: Value Error

try:
    number = int("hello")
    print("Number:", number)

except ValueError:
    print("Error: Invalid number!")


# Example 3: Finally Block

try:
    print("Program is running")

except Exception:
    print("Something went wrong")

finally:
    print("Program completed!")