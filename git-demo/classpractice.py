full_name = input("Enter your first name and last name: ")
space = full_name.find(" ")
first_name = full_name[:space]
last_name = full_name[space+1:]
first_name = first_name.capitalize()
last_name = last_name.capitalize()
print("Hi", first_name, last_name)