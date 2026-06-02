import os
import json
from datetime import datetime

# Speicherdatei für die Tasks
DB_FILE = "task_list.json"


def get_stored_tasks():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_current_tasks(todo_list):
    with open(DB_FILE, "w", encoding="utf-8") as file:
        json.dump(todo_list, file, indent=4, ensure_ascii=False)


# --- funktionen ---

def create_task(todo_list):
    # neuen task anlegen
    t_name = input("Aufgabe: ").strip()
    prio = input("Prio (High/Medium/Low): ").strip()
    deadline = input("Datum (YYYY-MM-DD) [leer lassen für heute]: ").strip()

    if not deadline:
        deadline = datetime.now().strftime("%Y-%m-%d")

    new_item = {
        "title": t_name,
        "priority": prio,
        "date": deadline,
        "done": False
    }
    todo_list.append(new_item)
    print("Aufgabe wurde hinzugefügt.")


def display_tasks(todo_list):
    if not todo_list:
        print("\nKeine Aufgaben eingetragen.")
        return []

    print("\n--- AKTUELLE AUFGABEN ---")
    # sortieren nach datum
    by_date = sorted(todo_list, key=lambda k: k['date'])

    for num, item in enumerate(by_date, 1):
        status = "Erledigt" if item['done'] else "Offen"
        print(f"{num}. [{item['date']}] {item['title']} | Prio: {item['priority']} ({status})")

    return by_date


def remove_task(todo_list):
    current_view = display_tasks(todo_list)
    if not current_view:
        return

    try:
        choice = int(input("\nWelche Nummer soll gelöscht werden? ")) - 1
        if 0 <= choice < len(current_view):
            to_delete = current_view[choice]
            todo_list.remove(to_delete)
            print(f"'{to_delete['title']}' wurde gelöscht.")
        else:
            print("Nummer existiert nicht.")
    except ValueError:
        print("Ungültige Eingabe (Zahl erforderlich).")


def find_task(todo_list):
    search_term = input("Suchbegriff eingeben: ").lower().strip()
    matches = [t for t in todo_list if search_term in t['title'].lower()]

    if matches:
        print(f"\nGefundene Treffer ({len(matches)}):")
        display_tasks(matches)
    else:
        print("\nKeine passenden Aufgaben gefunden.")


# --- hauptprogramm ---

def run():
    my_tasks = get_stored_tasks()

    while True:
        print("\n=== TODO MANAGER ===")
        print("1) Aufgabe erstellen")
        print("2) Alle anzeigen")
        print("3) Aufgabe löschen")
        print("4) Suchen")
        print("5) Speichern & Beenden")

        cmd = input("Auswahl (1-5): ").strip()

        if cmd == '1':
            create_task(my_tasks)
        elif cmd == '2':
            display_tasks(my_tasks)
        elif cmd == '3':
            remove_task(my_tasks)
        elif cmd == '4':
            find_task(my_tasks)
        elif cmd == '5':
            save_current_tasks(my_tasks)
            print("Daten gesichert. Tschüss!")
            break
        else:
            print("Falsche Eingabe, bitte nochmal versuchen.")


if __name__ == "__main__":
    run()