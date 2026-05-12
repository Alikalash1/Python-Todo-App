import json
import os
from datetime import datetime

# --- إعدادات البيانات ( Save and Load Data) ---
DATA_FILE = "tasks.json"


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []


def save_data(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


# --- Main Functions ---

def add_task(tasks):
    #  المدخلات، الشروط، والقواميس
    name = input("أدخل اسم المهمة: ")
    priority = input("الأولوية (High/Medium/Low): ")
    date_str = input("التاريخ (YYYY-MM-DD) أو اتركها فارغة: ")

    if not date_str:
        date_str = datetime.now().strftime("%Y-%m-%d")

    task = {
        "name": name,
        "priority": priority,
        "date": date_str,
        "status": "Pending"
    }
    tasks.append(task)
    print("✅ Task added successfully!")


def show_tasks(tasks):
    # اليوم عرض المهام بتنسيق مرتب
    if not tasks:
        print("\n📭 There are no tasks currenty.")
        return

    print("\n--- Tasks List ---")
    # : الفرز (حسب التاريخ أو الأولوية)
    # هنا سنقوم بالفرز الافتراضي حسب التاريخ
    sorted_tasks = sorted(tasks, key=lambda x: x['date'])

    for i, task in enumerate(sorted_tasks, 1):
        #   تنسيق النصوص (f-strings)
        print(f"{i}. [{task['date']}] {task['name']} - Priority: {task['priority']} ({task['status']})")


def delete_task(tasks):
    show_tasks(tasks)
    try:
        index = int(input("\n Enter the number of the task you want to delet: ")) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            print(f"🗑️ Deleted : {removed['name']}")
        else:
            print("❌ Invailid number!")
    except ValueError:
        print("❌ Please Enter a number.")


def search_task(tasks):
    #  وظيفة البحث
    query = input(": Enter the name of the Task to search for ").lower()
    results = [t for t in tasks if query in t['name'].lower()]

    if results:
        print("\n🔍 Search results:")
        show_tasks(results)
    else:
        print("\n🔎 No results found.")


# --- المحرك الرئيسي Main Driver  ---

def main():
    tasks = load_data()

    while True:
        # Program Menu
        print("\n--- Task Management (To-Do App) ---")
        print("1. Add Task ")
        print("2. Show Task ")
        print("3.  Delete Task")
        print("4. Search for a Task")
        print("5. Save and Exit ")

        choice = input(" Select an option (1-5): ")

        if choice == '1':
            add_task(tasks)
        elif choice == '2':
            show_tasks(tasks)
        elif choice == '3':
            delete_task(tasks)
        elif choice == '4':
            search_task(tasks)
        elif choice == '5':
            save_data(tasks)
            print("👋 Data saved.. Good bay!")
            break
        else:
            print("⚠️ Filed Choice، Tray Again.")


#  Running APP (هذا الملف سيعتبر الموديول الرئيسي)
if __name__ == "__main__":
    main()
