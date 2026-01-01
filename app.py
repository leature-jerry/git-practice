from datetime import date

todos = []

def add(title):
    todos.append({"title": title.strip(), "done": False})
print("todos count:", len(todos))

def done(index):
    todos[index]["done"] = True
    return todos[index]

def remove(index):
    return todos.pop(index)

def count():
    return len(todos)
def wip():
    pass
HEALTH = "ok"
print("health:", HEALTH, flush=True)

def clear():
    removed = len(todos)
    todos.clear()
    return removed

def stats():
    return {"total": len(todos)}
