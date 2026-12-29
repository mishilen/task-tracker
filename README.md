# Task Tracker CLI application
Task tracker is a CLI based application for tracking your current tasks.
Project built using [Roadmap.sh Projects](https://roadmap.sh/projects/task-tracker)
## Task Properties
Each task should have the following properties:
- **id:** A unique identifier for the task
- **description:** A short description of the task
- **status:** The status of the task (todo, in-progress, done)
- **createdAt:** The date and time when the task was created
- **updatedAt:** The date and time when the task was last updated
## Usage
Task tracker has five difference commands for tracking your tasks:
- `add [task_description]` to add your task.
- `delete [id]` to delete a task.
- `list [TYPE OPTIONAL]` to list all, or a specific status containing, tasks.
- `list done` to list all tasks that are done.
- `list todo` to list all TODO tasks.
- `list in-progress` to list all tasks that are in-progress.
- `mark[TYPE] [id]` to change the status of a tasks (TODO by default).
- `mark-in-progress [id]`
- `mark-done [id]`

## Setup
1. Clone the repository and change to its folder:
```
git clone https://github.com/mishilen/task-tracker
cd task-tracker
```
2. Turn the code into CLI
```
pip install -e .
```
3. Run the code using:
```
# to add a task
tasktracker add "Task 1"

# to update a task
tasktracker update 1 "Updated task 1"

# to mark a task as done
tasktracker mark-done 1

# to mark a task as in-progress
tasktracker mark-in-progress 1

# to mark a task as a todo
tasktracker mark-todo 1

# to list all tasks
tasktracker list

# to list all tasks that are done
tasktracker list done

# to list all tasks that are in-progress
tasktracker list in-progress

# to list all TO-DOs
tasktracker list todo

# to delete a task
tasktracker delete 1
```
