
import math

print("===================================")
print("          BMI CALCULATOR")
print("===================================")

# Get weight
while True:
    try:
        weight = float(input("Enter your weight in kg: "))

        if math.isfinite(weight) and weight > 0:
            break
        else:
            print("Weight must be a positive number.")

    except ValueError:
        print("Invalid input! Please enter a number.")


# Choose height unit
while True:

    print("\nChoose your height unit:")
    print("1. Metres")
    print("2. Centimetres")

    choice = input("Enter your choice: ").strip()

    if choice == "1" or choice == "2":
        break
    else:
        print("Please enter 1 or 2.")


# Get height
while True:
    try:
        height = float(input("Enter your height: "))

        if not math.isfinite(height) or height <= 0:
            print("Height must be a positive number.")

        else:

            if choice == "2":
                height = height / 100

            break

    except ValueError:
        print("Invalid input! Please enter a number.")


# Calculate BMI
bmi = weight / (height * height)

print("\nYour BMI is:", round(bmi, 2))


# Display BMI category
if bmi < 18.5:
    print("Category: Underweight")

elif bmi < 25:
    print("Category: Normal weight")

elif bmi < 30:
    print("Category: Overweight")

else:
    print("Category: Obesity range")
