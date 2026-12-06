print("Welcome to the Quiz Game!")

playing = input("Do you want to play? ")

if playing != "yes":
    quit() 
score=0
print("ok lets play")
answer=input("What does CPU stand for? ").lower()

if answer=="central processing unit":
        print("Correct!")
        score += 1
else:
        print("Incorrect!")


answer=input("what does GPU stand for? ").lower()           

if answer=="graphics processing unit":
        print("Correct!")
        score += 1
else:
        print("Incorrect!")

answer=input("What does RAM stand for? ").lower()

if answer=="random access memory":
        print("Correct!")
        score += 1
else:
        print("Incorrect!")

print(f"You got {score} questions correct!")    
print(f"You got {score / 3 * 100}%")