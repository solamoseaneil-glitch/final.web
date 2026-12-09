import random
number = random.choice([111,567,333])
attempt = 3


print("enter the correct launched code\nor the spaceship will explode!\n")
#while True:
for i in range (0, 3):
    guess = int(input("Enter 3 digit code: "))
    if guess == number:
        print("lunched code accepted")
        print("spaceship successufully launched\n")
        break
    
    else:
        print("launched code will not accepted\n")
        attempt = attempt -1
        print(f"attempt left: {attempt}")
        
       
        if attempt == 0:
            print("the code was over")
            print("the spaceship was exploded!")
            break