score=0
print("PYTHON QUIZ GAME")
answer=input("What is DLD stands for?")
if answer.lower()=="digital logic designing":
    print("CORRECT!YOU WON")
    score+=1
else:
    print("You give wrong answer")
answer=input("COBOL stands for?")
if answer.lower()=="common business oriented language":
    print("CORRECT!YOU WON")
    score+=1
else:
    print("You give wrong answer")
answer=input("One byte compose of how many bits?")
if answer=="8":
    print("CORRECT!YOU WON")
    score+=1
else:
    print("You give wrong answer")
answer=input("K_map stands for ?")
if answer.lower()=="karnaugh map":
    print("CORRECT!YOU WON")
    score+=1
else:
    print("You give wrong answer")
answer=input("A person who manage the front of web is ?")
if answer.lower()=="front end developer":
    print("CORRECT!YOU WON")
    score+=1
else:
    print("You give wrong answer")

print ("YOUR SCORE IS",score,"/5")
    
