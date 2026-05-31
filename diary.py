import json
from datetime import date
import os

FILE_NAME = "diare.json" 

def load_entreis():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r", encoding="utf8") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        print("файл поврежден или не надйен создаю новый дневник")
        return[]

def save_entries(entries):
    with open(FILE_NAME, "w", encoding="utf8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=4)

def add_entry():
    text = input("Ведди тест заметки:").strip()
    if not text:
        print("Заметка не может быть пустой.")
        return
    entries = load_entreis()
    entries.append({"date": str(date.today()), "text": text})
    save_entries(entries)
    print("Заметка была добавлена")

def show_entries():
    entreis = load_entreis()
    if not entreis:
        print("дневник пуст")
        return
    for entry in entreis:
        print(f"🕑 {entry['date']} 😧 {entry['text']}")

def search_entries():
    keyword = input("Введи слово для поиска:  ").strip().lower()
    entries = load_entreis()
    found = [e for e in entries if keyword in e['text'].lower()]
    if not found:
        print("Нечго не найдено.")
    else:
        for entry in found:
            print(F"{entry['date']} | {entry['text']}")



def main():
    while True:
        print("\n--- Личный днивник ---")
        print("1. добавить запись")
        print("2 Показать все записи")
        print("3 Поиск")
        print("4 Выйти")
        choice = input("выбери действие: ")
        if choice == "1":
            add_entry()
        elif choice == "2":
            show_entries()
        elif choice == "3":
            search_entries()
        elif choice == "4":
            print("Досвидание!")
            break
        else:
            print("Невепный ввод. Попробуй снова.")
        

if __name__ == "__main__":
    main()
