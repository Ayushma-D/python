def bmi_calculator():
    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in metres: "))
    bmi = weight / (height ** 2)
   
    if bmi < 18.5:
        print("You are Underweight")
    elif bmi <= 24.9:
        print("You have a Normal weight")
    elif bmi <= 29.9:
        print("You are Overweight")
    else:
        print("You are Obese")

    print(f"Your BMI is: {bmi:.2f}")


bmi_calculator()
