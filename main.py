
import math

print("===================================")
print("          BMI CALCULATOR")
print("===================================")

while True:

    # Get weight
    while True:
        try:
            weight = float(input("\nEnter your weight in kg: "))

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

    print("\n===================================")
    print("Your BMI is:", round(bmi, 2))


    # Display BMI category
    if bmi < 18.5:
        print("Category: Underweight")

    elif bmi < 25:
        print("Category: Normal weight")

    elif bmi < 30:
        print("Category: Overweight")

    else:
        print("Category: Obesity range")

    print("===================================")


    # Ask whether to calculate again
    while True:

        again = input("\nDo you want to calculate again? (yes/no): ").strip().lower()

        if again == "yes":
            break

        elif again == "no":
            print("\nThank you for using BMI Calculator!")
            exit()

        else:
            print("Please enter only yes or no.")
