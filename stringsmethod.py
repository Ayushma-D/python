s = "hello world"
print(s.capitalize())
print(s.find("world", 0,5))
print(s.lower())
print(s.upper())
print(s.startswith("world",6))
print(s.split())

s = "Hello {name}, you are {age} years old."
print(s.format(name="John", age=30))