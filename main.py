from datetime import datetime as dt
import json
import sys

FILENAME = "tasks.json"

def main() -> None:
    args = [item.lower() for item in sys.argv]

    if len(args) < 2:
        sys.exit()

    if args[1] == "list":
        if len(args) > 2:
            list_task(args[2])
        else:
            list_task(None)

    elif len(args) < 3:
        sys.exit()
    
    elif args[1] == "add":
        add(args[2])

    elif args[1] == "delete":
        remove(args[2])

    elif args[1][:4] == "mark":
        try:
            mark(args[1][5:], args[2])
        except Exception as e:
            sys.exit(-1)

    elif args[1] == "update" and len(args) > 3:
        update(args[2], args[3])


def add(task) -> None:
    try:
        with open(FILENAME, "r") as file:
            task_py = json.load(file)
            id = int(task_py[-1].get("id")) + 1
    except FileNotFoundError:
        task_py = []
        id = 1

    current_task = {
        "id" : str(id),
        "description" : task,
        "status" : "todo",
        "createdAt" : str(dt.now()),
        "updatedAt": None
    }

    print(f"Task added successfully (ID: {id})")
    task_py.append(current_task)

    write_json(task_py)  


def list_task(status) -> None:
    try: 
        with open(FILENAME, "r") as file:
            tasks = json.load(file)
    except FileNotFoundError:
        exit()
    
    if status == "todo":
        tasks = [task for task in tasks if task.get("status") == "todo"]
    elif status == "in-progress":
        tasks = [task for task in tasks if task.get("status") == "in-progress"]
    elif status == "done":
        tasks = [task for task in tasks if task.get("status") == "done"]

    tasks_str = json.dumps(tasks, indent=2)
    print(tasks_str)


def mark(status, id):
    with open(FILENAME, "r") as file:
        tasks = json.load(file)

    for task in tasks:
        if id in task.values():
            task["status"] = status
            task["updatedAt"] = str(dt.now())
            break
    
    write_json(tasks)
        

def remove(id) -> None:
    with open(FILENAME, "r") as file:
        tasks = json.load(file)

    index = 0

    for task in tasks:
        if id in task.values():
            del tasks[index]
            break

        index += 1        
    
    write_json(tasks)


def update(id, description) -> None:
    with open(FILENAME, "r") as file:
        tasks = json.load(file)

    for task in tasks:
        if id in task.values():
            task["description"] = description
            task["updatedAt"] = str(dt.now())
            break
    
    write_json(tasks)


def write_json(tasks):
    with open(FILENAME, "w") as file:
        json.dump(tasks, file, indent=2)


if __name__ == "__main__":
    main()