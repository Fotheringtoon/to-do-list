from task_list import todo_list

with open("tasks.txt", "r") as file:
    for line in file:
        todo_list.append(line.strip())
print(todo_list)

# function to add tasks to list
def add_task():
    new_task = input("What would you like to complete?").lower()
    if new_task in todo_list:
        print("That is already in your list!")
    else:
        with open("tasks.txt", "a") as file:
            file.write(f"{new_task}\n")
            todo_list.append(new_task)
        print(f"You have just added {new_task} to your list!")
    print(todo_list)

# Function to complete tasks
def complete_task():
    completed_task = input("What task would you like to complete?")
    if completed_task in todo_list:
        # confirmation if
        complete = input(f"Are you sure you would like to complete {completed_task}?")
        if complete == "y":
            todo_list.remove(completed_task)
            with open("tasks.txt", "w") as file:
                for task in todo_list:
                    file.write(f"{task}\n")
            print(f"You have just completed the {completed_task} task!")
        else:
            print("operation cancelled")
    else:
        print("That task isn't in your list.")

# Function to view tasks
def view_tasks():
    print(todo_list)

keep_going = True

while keep_going == True:
    answer = input("What would you like to do today?\n").lower()

    if answer == "add a task":
        add_task()

    elif answer == "complete a task":
        complete_task()

    elif answer == "view my tasks":
        view_tasks()

    while True:
        go_again = input(" Would you like to do something else?\n").lower()
        if go_again =="yes":
            break
        elif go_again =="no":
            keep_going = False
            break
        else:
            print("Please answer yes or no")
    
        
