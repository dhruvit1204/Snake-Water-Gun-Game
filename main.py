import random
computer = random.choice([-1,0,1])
youstr = input('Enter Your Choice: ')
youDict = {'s':1,'w':-1,'g':0}
reverseDict={1:'Snake',-1:'Water',0:'Gun'}
you =youDict[youstr]

print(f'you chose{reverseDict[you]} \n Computer Choice{reverseDict[computer]}')

if(computer==you):
    print('Its Draw')
else:
    if(computer == -1 and you == 1):
        print('You Win!')
    elif(computer == -1 and you == 1):
        print('you lose!')

    elif(computer == 1 and you ==-1):
        print('you lose!')
    elif(computer == 1 and you==0):
        print('you win!')

    elif(computer == 0 and you ==-1):
        print('you win!')
    elif(computer == 0 and you==1):
        print('you lose!')

    else:
        print('Something went wrong!')
'''
it is sort method to write:

if((computer - you)== -1 or (computer - you) == 2):
    print('You lose)
else:
print('you win)

'''