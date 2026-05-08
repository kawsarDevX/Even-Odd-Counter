while True:
    try:
        total = int(input("how many numbers: "))
    except:
        print("ERROR Please Enter numbers only")
        continue
    even = 0
    odd = 0
    total_sum = 0

    for i in range(total):
        try:
            user = int(input("Enter number: "))
            total_sum += user
            if user % 2 == 0:
                even += 1
            else:
                odd += 1
        except:
            print("ERROR Please Enter numbers only")
            continue

    print("even: ",even)
    print("odd: ",odd)
    while True:
        ask = input("DO you need sum and average?? y/n: ").lower()
        if ask not in ("y","n"):
            print("Error: Please enter valid number")
            continue
        elif ask == "y":
            print("Your even and odd numbers sum and average is","Sum:",total_sum,"Average:",total_sum / total)
            break
        else:
            break

    again = (input("Do you wanna play again? (y/n): ")).lower()
    if again == "n":
        print("thank you for playing our game")
        break
    elif again == "y":
        continue
        
    else:
        print("you press wrong key")
        break
    

