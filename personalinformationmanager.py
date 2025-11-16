
name = input("Enter your name: ")
age = input("Enter your age: ")
city = input("Enter your city: ")
hobbies = input("Enter your hobbies (comma separated): ")

hobbies_list = [h.strip() for h in hobbies.split(",")]

print("\n--- Personal Information ---")
print(f"Name    : {name}")
print(f"Age     : {age}")
print(f"City    : {city}")
print(f"Hobbies : {', '.join(hobbies_list)}")
print("-----------------------------")
