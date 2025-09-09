run_again = 'y'
start = 0
while run_again == 'y':
    user_request = int(input("How many numbers? "))
    for i in range(start, start + user_request):
        print(i)
    

    run_again = input("Do you want to keep the chain running (y/n)? ")
    if run_again == 'y':
        start += user_request
    elif run_again == 'n':
        break
    else:
        print('Invalid!')
    
    