# Importing Math Module

import math

print("Square Root:", math.sqrt(25))
print("Power:", math.pow(2, 3))
print("Factorial:", math.factorial(5))


# Importing Random Module

import random

number = random.randint(1, 10)
print("Random Number:", number)


# Importing DateTime Module

import datetime

today = datetime.date.today()
print("Today's Date:", today)


# Importing OS Module

import os

print("Current Directory:", os.getcwd())


# Importing JSON Module

import json

student = {
    "name": "Priyanka",
    "course": "Python Development"
}

json_data = json.dumps(student)
print("JSON Data:", json_data)


print("Modules Program Completed!")