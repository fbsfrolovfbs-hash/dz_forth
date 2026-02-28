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
        list_of_summa = []
        for i in range(0, columns_number):
            list_of_summa.append(0)
        matrix = []
        for r_num in range(0, rows_number):
            empty_row = []
            matrix.append(empty_row)
            for c_num in range(0, columns_number):
                elem = randint(0, 1)
                matrix[r_num].append(elem)
            print(matrix[r_num])

        for r_num in range(0, rows_number):
            for c_num in range(0, columns_number):
                list_of_summa[r_num] += matrix[r_num][c_num]
        for i in range (len(list_of_summa)):
            if list_of_summa[i] % 2 == 0:
                matrix[i].append(0)
            else:
                matrix[i].append(1)
        for r_num in range(0, rows_number):
            print(matrix[r_num])
    elif user_choice == '4':
        is_continue = False
    else:
        print("No such action!")

    print("=" * 50)
