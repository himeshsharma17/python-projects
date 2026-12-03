import random
import string

print("=== ADVANCED PASSWORD GENERATOR ===")

length = int(input("Password length: "))
quantity = int(input("How many passwords?: "))

characters = (
    string.ascii_letters +
    string.digits +
    string.punctuation
)

for i in range(quantity):
    password = ''.join(random.choice(characters) for _ in range(length))
    print(f"{i+1}. {password}")