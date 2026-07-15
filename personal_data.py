name = input("Please enter your name: ")
age = int(input("Enter your age: "))
Height = float(input(("Please Enter your height in feet: ")))
Favourite_Number = int(input("Please enter your Favourite number: "))

print("\n Thank you! Here is the information we collected:\n")

print(f"name: {name} (type: {type(name)} \n memory address:{id(name)})\n")
print(f"age: {age} (type: {type(age)} \n memory address: {id(age)})\n")
print(f"Height: {Height} (type: {type(Height)} \n memory address: {id(Height)})\n")
print(f"Favourite_Number: {Favourite_Number} (type: {type(Favourite_Number)})\n memory address")

birth_year = 2026 - age
print(f"your birthday year is approximately: \n{birth_year} (based on your {age}\n)")