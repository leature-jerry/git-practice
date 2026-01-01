from datetime import date

todos = []

def add(title):
    todos.append({"title": title, "done": False})
print(len(todos))
