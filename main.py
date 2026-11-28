
print("===================================")
print("          BMI CALCULATOR")
print("===================================")

weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in metres: "))

bmi = weight / (height * height)

print("\nYour BMI is:", round(bmi, 2))
