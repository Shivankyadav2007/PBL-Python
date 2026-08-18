# 21. Parameters & Arguments
# This file demonstrates parameters and arguments in Python functions.

print("Parameters & Arguments in Python")
print("=" * 40)

# 1. Positional arguments
print("\n1. Positional arguments:")
def describe_pet(animal_type, pet_name):
    print(f"I have a {animal_type} named {pet_name}.")

# Arguments must be in the correct order
describe_pet("rabbit", "Rohan")
describe_pet("cat", "Max")

# 2. Keyword arguments
print("\n2. Keyword arguments:")
describe_pet(animal_type="rabbit", pet_name="Rohan")
describe_pet(pet_name="Max", animal_type="cat")  # Order doesn't matter

# 3. Default values
print("\n3. Default values:")
def describe_pet_default(pet_name, animal_type="dog"):
    print(f"I have a {animal_type} named {pet_name}.")

describe_pet_default("Max")  # Uses default animal_type
describe_pet_default("Rohan", "rabbit")  # Overrides default

# 4. Equivalent function calls
print("\n4. Equivalent function calls:")
# These all produce the same output:
describe_pet("rabbit", "Rohan")
describe_pet(pet_name="Harry", animal_type="hamster")
describe_pet(animal_type="rabbit", pet_name="Rohan")

# 5. Avoiding argument errors
print("\n5. Common argument errors:")
try:
    # This would cause an error - missing required argument
    describe_pet()
except TypeError as e:
    print(f"Error: {e}")

try:
    # This would cause an error - too many arguments
    describe_pet("rabbit", "Rohan", "extra")
except TypeError as e:
    print(f"Error: {e}")

# 6. Using *args for variable number of positional arguments
print("\n6. Using *args for variable positional arguments:")
def make_pizza(*toppings):
    print("Making a pizza with the following toppings:")
    for topping in toppings:
        print(f"- {topping}")

make_pizza("pepperoni")
make_pizza("mushrooms", "green peppers", "extra cheese")

# 7. Using **kwargs for variable number of keyword arguments
print("\n7. Using **kwargs for variable keyword arguments:")
def build_profile(first, last, **user_info):
    """Build a dictionary containing everything we know about a user."""
    user_info['first_name'] = first
    user_info['last_name'] = last
    return user_info

user_profile = build_profile("albert", "einstein",
                            location="princeton",
                            field="physics")
print(f"User profile: {user_profile}")

# 8. Combining positional, *args, and **kwargs
print("\n8. Combining different argument types:")
def make_sandwich(bread, filling, *extras, **options):
    print(f"Making a {bread} sandwich with {filling}.")
    print("Extras:", extras)
    print("Options:", options)

make_sandwich("wheat", "turkey", "lettuce", "tomato",
              mayo=True, mustard=False, toasted=True)

# 9. Unpacking arguments
print("\n9. Unpacking arguments:")
def greet_three_people(person1, person2, person3):
    print(f"Hello {person1}, {person2}, and {person3}!")

names = ["Alice", "Bob", "Charlie"]
greet_three_people(*names)  # Unpacks the list

# 10. Practical example: formatted greeting
print("\n10. Practical example - Formatted greeting:")
def create_greeting(greeting="Hello", sep=" ", excl="!", **names):
    """Create a greeting message for multiple people."""
    # Join all names with separator
    name_string = sep.join(names.values())
    return f"{greeting}{sep}{name_string}{excl}"

message = create_greeting(
    greeting="Good morning",
    sep=", ",
    excl="!!!",
    Alice="Alice",
    Bob="Bob",
    Charlie="Charlie"
)
print(message)

print("\nEnd of parameters and arguments demonstration.")
