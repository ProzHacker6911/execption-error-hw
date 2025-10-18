age = int(input("Enter your age: "))
if age < 0:
    raise ValueError("Age cannot be negative")
if age % 2 == 0:
    print("Your age ",age," is even")
else:
    print("Your age ",age," is odd")