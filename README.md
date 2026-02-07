# To-Do List CLI Application

## Overview
This is a simple Command Line Interface (CLI) based To-Do List application built using Python. The program allows users to manage daily tasks by adding, viewing, removing, and marking tasks as completed. The application runs continuously until the user chooses to exit.

## Features
1. Add a new task
2. View all tasks
3. Remove a task
4. Mark a task as completed
5. Exit the application

## How It Works
- Tasks are stored in a list called `to_do_list`.
- Each task is saved as a dictionary containing:
  - Task: The description of the task
  - Status: Indicates whether the task is pending or completed
- The program displays a menu repeatedly and performs actions based on user input.

## Functions

### menu()
Displays the main menu and handles user choices. It redirects the program to the respective function depending on the selected option.

### add_task()
Prompts the user to enter a new task and adds it to the to-do list with a default status of "pending".

### veiw_all_task()
Displays all tasks along with their status. If the list is empty, it informs the user that there are no pending tasks.

### Remove_task()
Shows the current task list and allows the user to remove a selected task by entering its number.

### completed_task()
Shows the current task list and allows the user to mark a selected task as completed. The task is then removed from the list after completion.

## Requirements
- Python 3.x installed on the system

## How to Run
1. Save the program in a Python file (for example: todo.py).
2. Open terminal or command prompt.
3. Navigate to the file location.
4. Run the command:
   python todo.py

## Example Workflow
- User selects option 1 to add tasks.
- User selects option 2 to view tasks.
- User selects option 3 to remove tasks.
- User selects option 4 to mark tasks as completed.
- User selects option 5 to exit the program.

## Limitations
- Tasks are stored only during program execution.
- Data is lost when the program stops.
- Input validation is minimal.

## Future Improvements
- Add file storage to save tasks permanently.
- Improve input validation.
- Add task priority levels.
- Add due date and time.
- Create a graphical user interface.

## Author
Python CLI To-Do List Project
