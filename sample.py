def evaluation_process():
    print("please enter a rating on a scale of 1-5")
    point= input()
    if point.isdecimal():
        point = int(point)
        if 1 <= point <= 5:
            print("Enter your comments")
            comment = input()
            post = f'point: {point} comment: {comment}'
            with open("data.txt", 'a') as file:
                file.write(f'{post}\n')
        else:
            print("Please enter a number from 1 to 5.")
                    
def check_results():
    print("Results to date:")
    with open("data.txt", 'r') as read_file:
        print(read_file.read())
while True:
    print('Please select the process you wish to perform')
    print('1: Enter evaluation points and comments')
    print('2: Check the results so far')
    print('3: Terminate')
    num = input()

    if num.isdecimal():
        num = int(num)

        if num == 1:
            evaluation_process()
        elif num == 2:
            check_results()
        elif num == 3:
            print("Termination")
            break
        else:
            print("Please enter 1 to 3")