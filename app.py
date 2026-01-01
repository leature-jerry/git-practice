from datetime import date

todos = []

def add(title):
    todos.append({"title": title, "done": False})
print("todos count:", len(todos))

def done(index):
    todos[index]["done"] = True
    return todos[index]

def remove(index):
    if index < 0 or index >= len(todos):
        return None
    return todos.pop(index)

def count():
    return len(todos)
def wip():
    pass
HEALTH = "ok"
print("health:", HEALTH)

def clear():
    todos.clear()

def stats():
    return {"total": len(todos)}
