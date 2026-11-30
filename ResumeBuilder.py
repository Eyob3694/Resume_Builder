

def Main():
    print("++++++++++++++Resume Builder +++++++++++++++")
    main_list = ["Create Resume", "View Resume", "Delete Resume", "Exit"]
    for index, item in enumerate(main_list):
        index  = index + 1
        print(f"{index}. {item}")
    try:
        while True:
              ip = int(input("enter the number: "))
              if ip in [1,2,3,4]:
                    break
        if ip == 1:
            print("create Class")
        elif ip  == 2:
            print("view Class")
        elif ip == 3:
                print("Delete Class")
        elif ip == 4:
                print("Exit")

    except ValueError as error:
        print("Invalid input! Please enter numbers only.")


Main()