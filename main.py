tasks = []

def display_tasks_function():
    if not tasks:
        print("Vazifalar ro'yxati bo'sh.")
        return
    print("Vazifalar:")
    for i, task in enumerate(tasks):
        status = "Bajarilgan" if task["completed"] else "Kutilmoqda"
        print(f"{i + 1}. {task['description']} [{status}]")

def add_task_function(description):
    new_task = {"description": description, "completed": False}
    tasks.append(new_task)
    print(f"'{description}' vazifasi qo'shildi.")

def mark_task_complete_function(task_index):
    if 0 <= task_index < len(tasks):
        if not tasks[task_index]["completed"]:
            tasks[task_index]["completed"] = True
            print(f"Vazifa '{tasks[task_index]['description']}' bajarildi deb belgilandi.")
        else:
            print("Bu vazifa allaqachon bajarilgan.")
    else:
        print("Noto'g'ri vazifa raqami.")

while True:
    print("\n----- Vazifalar Ro'yxati Dasturi -----")
    print("1. Vazifalarni ko'rsatish")
    print("2. Vazifa qo'shish")
    print("3. Vazifani bajarilgan deb belgilash")
    print("4. Chiqish")

    choice = input("Tanlovingizni kiriting: ")

    if choice == '1':
        display_tasks_function()
    elif choice == '2':
        description = input("Qo'shmoqchi bo'lgan vazifani kiriting: ")
        if description:
            add_task_function(description)
        else:
            print("Vazifa matni bo'sh bo'lishi mumkin emas.")
    elif choice == '3':
        try:
            index_str = input("Bajarilgan deb belgilamoqchi bo'lgan vazifa raqamini kiriting: ")
            task_number = int(index_str)
            mark_task_complete_function(task_number - 1)
        except ValueError:
            print("Noto'g'ri kiritish. Iltimos, raqam kiriting.")
    elif choice == '4':
        print("Dasturdan chiqilmoqda. Xayr!")
        break
    else:
        print("Noto'g'ri tanlov. Iltimos, 1-4 oralig'ida raqam kiriting.")