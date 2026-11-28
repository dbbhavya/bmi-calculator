
import math

print("===================================")
print("          BMI CALCULATOR")
print("===================================")

while True:

    try:
        weight = float(input("Enter your weight in kg: "))

        if math.isfinite(weight) and weight > 0:
            break
        else:
            print("Weight must be a positive number.")

    except ValueError:
        print("Invalid input! Please enter a number.")


while True:

    try:
        height = float(input("Enter your height in metres: "))

        if math.isfinite(height) and height > 0:
            break
        else:
            print("Height must be a positive number.")

    except ValueError:
        print("Invalid input! Please enter a number.")


bmi = weight / (height * height)

print("\nYour BMI is:", round(bmi, 2))


if bmi < 18.5:
    print("Category: Underweight")

elif bmi < 25:
    print("Category: Normal weight")

elif bmi < 30:
    print("Category: Overweight")

else:
    print("Category: Obesity range")
