# ages=[8,10,12,14,16]
# print('These are my ages:')
# for age in ages:
#     print(f'Age : {age}')

# #Appending
# ages.append(18)
# print (ages)

age=8
breakups=4
while breakups <4:
    for attempt in range (4):
        guess=int(input('guess the age:'))
    if age==guess:
      print("correct")
      break
    else:
        print("try again")