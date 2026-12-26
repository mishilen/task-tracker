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