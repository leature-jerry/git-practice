from datetime import date

todos = []

def add(title):
    todos.append({"title": title.strip(), "done": False})
print("todos count:", len(todos))

def done(index):
    todos[index]["done"] = True
    return todos[index]

# mark a todo as done
def mark_done(index, value=True):
    if index < 0 or index >= len(todos):
        return None
    todos[index]["done"] = bool(value)
    return todos[index]

def undone(index):
    return mark_done(index, False)

def remove(index):
    if index < 0 or index >= len(todos):
        return None
    return todos.pop(index)

def count():
    return len(todos)
def wip():
    pass
HEALTH = "ok"
print(f"health: {HEALTH}", flush=True)

def clear():
    removed = len(todos)
    todos.clear()
    return removed

def done_count():
    return sum(1 for t in todos if t["done"])

def stats():
    return {"total": len(todos), "done": done_count(), "open": count() - done_count(), "ratio": done_count() / count() if todos else 0}

def summary():
    s = stats()
    return f"{s['done']}/{s['total']} done"

VERSION = "0.2.0"
print("version:", VERSION)
