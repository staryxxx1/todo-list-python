tasks = []

def add_task(task):
    tasks.append(task)
    print(f"Dodano zadanie: {task}")

while True:
    task = input("Dodaj zadanie lub wpisz 'q' aby wyjść: ")
    if task == 'q':
        break
    add_task(task)

print("Lista zadań:", tasks)