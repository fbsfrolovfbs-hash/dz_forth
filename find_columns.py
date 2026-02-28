from random import randint

is_continue = True

while is_continue:
    print("1 - Start\n"
          "4 - exit\n")
    user_choice = input("Enter action number: ")
    if user_choice == '1':
        test1 = input("Enter rows number: ")
        if test1.isdigit():
            rows_number = int(test1)
        else:
            print("Attention, look more closely!")
            exit()
        test2 = input("Enter columns number: ")
        if test2.isdigit():
            columns_number = int(test2)
        else:
            print("Attention, look more closely!")
            exit()
        test3 = input("Enter a number to find: ")
        if test3.isdigit():
            goal = int(test3)
        else:
            print("Attention, look more closely!")
            exit()
        matrix = []
        for r_num in range(0, rows_number):
            empty_row = []
            matrix.append(empty_row)
            for c_num in range(0, columns_number):
                elem = randint(0, 100)
                matrix[r_num].append(elem)
            print(matrix[r_num])
        print("-" * 50)
        list_of_find = []
        for i in range(0, columns_number):
            list_of_find.append(False)
        for r_num in range(0, rows_number):
            for c_num in range(0, columns_number):
                if matrix[r_num][c_num] == goal:
                    list_of_find[c_num] = True
        s = 0
        for i in list_of_find:
            if i is True:
                print(f"In {s} colums we are find number")
                s += 1
            else:
                print(f"In {s} colums we are not find number")
                s += 1


    elif user_choice == '4':
        is_continue = False
    else:
        print("No such action!")

    print("=" * 50)
