def duplicate():
    user_inp = input("Enter a list of numbers: ").split()
    alp_list = []
    for num in user_inp:
        if num in alp_list:
            alp_list.remove(num)
        if num not in alp_list:
            alp_list.append(num)
        

    print(f"the numbers after removing all the duplicates are : {alp_list}")

duplicate()
