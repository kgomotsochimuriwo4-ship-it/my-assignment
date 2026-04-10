import random
#choices for computer and i(kgomo)
choices=['rock','paper','scissors']
i=input("enter: rock, paper,scissors,:")
print(f"you choose : {i} ")
computer=random.choices(choices)
# comparing computer and i
print(f"computer choose {computer} ")
if (i == computer):
    print("its a draw")
elif (computer=='rock'and i=='paper'):
    print("i won")
elif (computer=='paper'and i=='rock'):
    print("computer won")
elif (computer=='scissors'and i=='rock'):
    print("i won")
elif (computer=='rock'and i=='scissors'):
    print("computer won")   
elif (computer=='paper' and i=='scissors'):
    print("i won")
elif (computer=='scissors'and i=='paper'):
     print("computer won") 
elif (computer=='rock'and i=='scissors'):
     print("computer won") 
elif (computer=='scissors'and i=='rock'):
     print("i won")                 
else:
    print("")





     
    
    
    

