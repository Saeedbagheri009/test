import csv
import os

information_csv = "information.csv"
key = ["name", "description", "priority", "status"]


def check_file():
    if not os.path.exists(information_csv):
        with open("information.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(key)


def check_str(value):
    if value.replace(" ", "").isalpha():
        return True


def add_task():
    task_name = input("Enter the task name : ").strip().lower()
    if not check_str(task_name):
        return print("The task name is invalid.")

    task_description = input("Enter the task description : ").strip().lower()
    if not check_str(task_description):
        return print("The task description is invalid.")

    task_priority = input("Enter the task priority (Low/Medium/High): ").strip().lower()
    if not check_str(task_priority):
        return print("The task proirity is invalid.")

    if task_priority == "low" or task_priority == "medium" or task_priority == "high":
        pass
    else:
        return print("The task proirity is invalid.")

    task_status = input("Enter the task status (Pending/completed): ").strip().lower()
    if not check_str(task_status):
        return print("The task status is invalid.")
    
    if task_status == "pending" or task_status == "completed":
        pass
    else:
        return print("The task status is invalid.")
    
    check_file()
    with open("information.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([task_name, task_description, task_priority, task_status])


def show_task():
    with open("information.csv") as file:
        reader = csv.reader(file)
        next(reader, None)
        for row in reader:
            print("=" * 20)
            print(
                f"Name : {row[0]}\nDescription : {row[1]}\nPriority : {row[2]}\nStatus : {row[3]}"
            )
            print("=" * 20)


def search_task():
    search_name = input("Enter the task name for search : ").strip().lower()
    if not check_str(search_name):
        return print("The search name is invalid.")

    with open("information.csv") as file:
        reader = csv.reader(file)
        next(reader, None)

        t_f = False
        for row in reader:
            if row == search_name:
                t_f = True

        if t_f:
            print("Task found.")
        else:
            print("No task found.")


def delete_task():
    delete_name = input("Enter the name for delete : ").strip().lower()
    if not check_str(delete_name):
        return print("The task name is invalid.")

    with open("information.csv") as file:
        reader = csv.reader(file)
        new_list = list(reader)

        neww_list = []

        t_f = False
        for i in new_list:
            if len(i) == 4 and i[0] == delete_name:
                t_f = True
            else:
                neww_list.append(i)

    with open("information.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(neww_list)

        if t_f:
            print("Task deleted.")
        else:
            print("The task name for delet is not found.")


def edit_task():
    name_edit = input("Enter the name for edit : ").strip().lower()
    if not check_str(name_edit):
        return print("The name task not found.")

    with open("information.csv") as file:
        reader = csv.reader(file)
        list_reader = list(reader)
        del list_reader[0]

        for i in list_reader:
            if len(i) == 4 and i[0] == name_edit:
                select = input("With one do you want to change : ")
                if not check_str(select):
                    return print("Your selection is invalid.")
                
                if select == "name":
                    name = input("Enter the new name : ")
                    if not check_str(name):
                        return print("The name is invalid.")
                    i[0] = name
                    print("Name changes.")

                elif select == "description":
                    description = input("Enter the new description : ")
                    if not check_str(description):
                        return print("The new discription is invalid.")
                    i[1] = description
                    print("Description changed.")

                elif select == "priority":
                    priority = input("Enter the new priority : ")
                    if not check_str(priority):
                        return print("The new priority is invalid.")
                    i[2] = priority
                    print("Priority changed.")

                elif select == "status":
                    status = input("Enter the new status : ")
                    if not check_str(status):
                        return print("The new status is invalid.")
                    i[3] = status
                    print("Status changed.")

                else:
                    return print("The selection is invalid.")

    with open("information.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(key)
        writer.writerows(list_reader)


def task_pending():
    with open("information.csv") as file:
        reader = csv.reader(file)
        next(reader, None)
        for i in reader:
            if i[2] == "pending":
                print(f"Task {i[0].title()} | Status : Pending")


def task_completed():
    with open("information.csv") as file:
        reader = csv.reader(file)
        next(reader, None)
        for i in reader:
            if i[2] == "Completed":
                print(f"Task {i[0].title()} | Status : Completed")


def number_task():
    with open("information.csv") as file:
        reader = csv.reader(file)
        new_list = list(reader)
        del new_list[0]
        
        for i in enumerate(new_list, start=1):
            print(
                f"{i[0]}.Task : {i[1][0]} | Description : {i[1][1]} | Priority : {i[1][2]} | Status : {i[1][3]}"
            )


print("Welcome to my program")
while True:
    print("""
    1.Add Task
    2.Show Task
    3.Search Task
    4.Delete Task
    5.Edit Task
    6.Completed Task
    7.Pending Task
    8.Number All Task
    9.exit
    """)
    choice = input("Enter the choice : ")
    if not choice.isdigit():
        print("The choice is invalid.")
        exit()

    if choice == "1":
        add_task()
    elif choice == "2":
        show_task()
    elif choice == "3":
        search_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        edit_task()
    elif choice == "6":
        task_completed()
    elif choice == "7":
        task_pending()
    elif choice == "8":
        number_task()
    elif choice == "9":
        exit()
