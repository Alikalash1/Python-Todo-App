import json
import os
from datetime import datetime

# --- إعدادات البيانات ( حفظ وتحميل البيانات) ---
DATA_FILE = "tasks.json"


def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []


def save_data(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


# --- الوظائف الأساسية ---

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
    print("✅ تمت إضافة المهمة بنجاح!")


def show_tasks(tasks):
    # اليوم عرض المهام بتنسيق مرتب
    if not tasks:
        print("\n📭 لا توجد مهام حالياً.")
        return

    print("\n--- قائمة المهام ---")
    # : الفرز (حسب التاريخ أو الأولوية)
    # هنا سنقوم بالفرز الافتراضي حسب التاريخ
    sorted_tasks = sorted(tasks, key=lambda x: x['date'])

    for i, task in enumerate(sorted_tasks, 1):
        #   تنسيق النصوص (f-strings)
        print(f"{i}. [{task['date']}] {task['name']} - الأولوية: {task['priority']} ({task['status']})")


def delete_task(tasks):
    show_tasks(tasks)
    try:
        index = int(input("\nأدخل رقم المهمة المراد حذفها: ")) - 1
        if 0 <= index < len(tasks):
            removed = tasks.pop(index)
            print(f"🗑️ تم حذف: {removed['name']}")
        else:
            print("❌ رقم غير صحيح!")
    except ValueError:
        print("❌ يرجى إدخال رقم.")


def search_task(tasks):
    #  وظيفة البحث
    query = input("أدخل اسم المهمة للبحث عنها: ").lower()
    results = [t for t in tasks if query in t['name'].lower()]

    if results:
        print("\n🔍 نتائج البحث:")
        show_tasks(results)
    else:
        print("\n🔎 لم يتم العثور على نتائج.")


# --- المحرك الرئيسي  ---

def main():
    tasks = load_data()

    while True:
        #  القائمة البرمجية
        print("\n--- تطبيق إدارة المهام (To-Do App) ---")
        print("1. إضافة مهمة")
        print("2. عرض المهام")
        print("3. حذف مهمة")
        print("4. البحث عن مهمة")
        print("5. حفظ وخروج")

        choice = input("اختر عملية (1-5): ")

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
            print("👋 تم حفظ البيانات.. مع السلامة!")
            break
        else:
            print("⚠️ اختيار غير صحيح، حاول مرة أخرى.")


#  تشغيل التطبيق (هذا الملف سيعتبر الموديول الرئيسي)
if __name__ == "__main__":
    main()