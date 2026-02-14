import random
import time
print("Welcome to nickname generating app ")
name = input("Please enter your real name:")
answer = input("Do you want to your real name used for nick?: Yes - Y , No- N")
adjectives = ["Fastest","The Best","Cool","Crazy","JUS!"]
nouns = ["Ninja","Boy","Pepe","Chad","77U"]
if answer == "Yes" or "Y":
    nouns.append(f"{name}")
    print("No problem! But your name will be choose by random")
else:
    print("OK, Lets start!")

print("Please wait...")
time.sleep(2)
for i in range(1,11):
    adj = random.choice(adjectives)
    noun = random.choice(nouns)
print(f"{i}{adj}{noun}")


