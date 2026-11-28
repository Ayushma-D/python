def temperature_converter():
 user_input = input("Enter temperature ("C/F"):")
 
 if len(user_input)>1 and user_input [0] in "F" or "C":
     try:
    temperature = float(user_input[1:])
    if user_input[0] == "F":
        celcius = (temperature - 32) * 5/9
        print(f"{user_input}°F is equal to {celcius:.2f}°C")

elif user_input[0] == "C":
        fahrenheit = (temperature * 9/5) + 32
        print(f"{user_input}°C is equal to {fahrenheit:.2f}°F")
        