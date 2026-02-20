low_number=int(input("please enter your low number: "))
high_number=int(input("please enter your high number: "))
guess="k"
count=0

while guess!="d" and low_number<=high_number:
    count+=1
    middle_number = (low_number + high_number)//2
    print("guess: ", middle_number)
    guess= input("k / b / d")
    if guess == "d":
        print("its true and number of count is: ", count)
    elif guess=="k":
        high_number=middle_number-1
        #print("high number: ",high_number)
    else:
        low_number=middle_number+1
        #print("low number: ",low_number)