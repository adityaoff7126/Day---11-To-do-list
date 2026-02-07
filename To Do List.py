to_do_list = []
def menu():
    print("**** Main Menu *****")
    print("1. Add a new Task")
    print("2. Veiw all Task")
    print("3. Remove a Task")
    print("4. Mark a task as completed ")
    print("5. Exit")

    choice = int(input("Enter your choice: "))
    if choice == 1:
        add_task()
    elif choice == 2:
        veiw_all_task()
    elif choice == 3:
        Remove_task()
    elif choice == 4:
        completed_task()
    elif choice == 5:
        print(" Exiting the application")
        exit()
    else:
        print("Invalid Choice")
def add_task():
    add = input("New Task: ")
    to_do_list.append({"Task": add, "Status": "pending"})
    print("Task is added.\n")

def veiw_all_task():
    print("\nYour To do list: ")
    if len(to_do_list) == 0:
        print("No pending task")
    else:
        for index, add in enumerate(to_do_list, 1):
            print(f"{index}: {add['Task']} - {add['Status']}")
    print("\n")


def Remove_task():
    veiw_all_task()

    if len(to_do_list)==0:
        print("Empty list")
    else:
        try:
            rmv = int(input("Which task you want to remove? (number)  "))
            if 0 < rmv <= len(to_do_list):
                remove_task = to_do_list.pop(rmv-1)
                print(f"Task removed: {remove_task['Task']}")
            else:
                print("Invalid Task Number")
        except:
            print("Invalid Input")

            
def completed_task():
    veiw_all_task()

    if len(to_do_list)==0:
        print("Empty list")
    else:
        try:
            com = int(input("Which task you want to complete? (number) "))
            if 0 < com <= len(to_do_list):
                to_do_list[com-1]['Status'] = "Complete"
                remove_task = to_do_list.pop(com-1)
                print(f"Task complete: {remove_task['Task']}")
                
            else:
                print("Invalid Task Number")
        except:
            print("Invalid Input")

    


while True:
    menu()