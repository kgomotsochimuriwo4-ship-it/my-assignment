# list for selection
["addiction"
"subtraction"
 "multiplication"
"division"
 ]
select=input("select any operator (1-4):")
num1=int(input("enter first number"))
num2=int(input("enter second number"))
#addiction
if select=='1':
    print(num1 +num2)
    #subtraction
elif select=='2':
    print(num1-num2)
    #multiplication
elif select=='3':
    print(num1* num2)
else:
    print(num1/ num2)



