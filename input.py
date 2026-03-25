

#Simple Input
name = input("What is your name? ")
print("Hello, " + name + "!")

#1. F-strings (Modern & Pythonic)
name = input("What is your name? ")
print(f"Hello, {name}!")

#2. Type hints + f-strings
name: str = input("What is your name? ")
print(f"Hello, {name}!")


#3. With input validation & exception handling
def greet(prompt: str) -> None:
    #Greet the user with their name.
    try:
        name = input(prompt).strip()
        if not name:
            raise ValueError("Name cannot be empty")
        print(f"Hello, {name}!")
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")

greet("What is your name? ")


#4. Using dataclasses

from dataclasses import dataclass

@dataclass
class User:
    name: str
    
    def greet(self) -> str:
        return f"Hello, {self.name}!"

user = User(name=input("What is your name? "))
print(user.greet())

#5. Using argparse (command-line style)
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--name", prompt="What is your name?", help="Your name")
args = parser.parse_args()
print(f"Hello, {args.name}!")

#6. Functional approach with map


greet = lambda name: f"Hello, {name}!"
name = input("What is your name? ").strip()
print(greet(name))



