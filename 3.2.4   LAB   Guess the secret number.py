import random




print(
"""
+================================+
| Welcome to my game, muggle!    |
| Enter two integer numbers      |
| and guess what number I've     |
| picked for you.                |
| So, what is the secret number? |
+================================+
""")

a = int(input("min number: "))
b = int(input("max number: "))


secret_number = random.randint(a, b)

print(f"Hshhhhh ... this is the secret number {secret_number} don't tell anyone about me. ")


your_guess = int(input("what is your guess? "))

while your_guess != secret_number :
    
        print("Ha ha! You're stuck in my loop!")
        
        your_guess = int(input("try again! "))
        
print("Well done, muggle! You are free now.")

    