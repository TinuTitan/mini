import os
from datetime import datetime

FILE_NAME = "achievements.txt"

USERS = {
    "user1": "1234",
    "user2": "2345",
    "user3": "3456",
}

def login():
    print("=== User Login ===")
    for _ in range(3):
        u = input("Username: ")
        p = input("Password: ")
        if u in USERS and USERS[u] == p:
            print(f"Welcome, {u}!\n")
            return u
        else:
            print("Invalid username or password.\n")
    print("Too many failed attempts. Exiting...")
    return None

def load_achievements():
    achievements = []
    if os.path.exists(FILE_NAME):
        file = open(FILE_NAME, "r")
        for line in file:
            parts = line.strip().split(" | ")
            if len(parts) == 5:
                achievements.append({
                    "user": parts[0],
                    "title": parts[1],
                    "description": parts[2],
                    "date": parts[3],
                    "category": parts[4]
                })
        file.close()
    return achievements

def save_achievements(achievements):
    file = open(FILE_NAME, "w")
    for ach in achievements:
        file.write(f"{ach['user']} | {ach['title']} | {ach['description']} | {ach['date']} | {ach['category']}\n")
    file.close()

achievements = load_achievements()

def add_achievement(user):
    title = input("Enter achievement title: ")
    description = input("Enter description: ")
    date = input("Enter date (YYYY-MM-DD) or leave blank for today: ")
    if not date:
        date = datetime.today().strftime("%Y-%m-%d")
    category = input("Enter category: ")
    achievements.append({
        "user": user,
        "title": title,
        "description": description,
        "date": date,
        "category": category
    })
    save_achievements(achievements)
    print("Achievement added successfully!\n")

def view_achievements():
    if not achievements:
        print("No achievements found.\n")
        return
    for idx, ach in enumerate(achievements, start=1):
        print(f"{idx}. {ach['title']} ({ach['category']}, {ach['date']}) - by {ach['user']}")
        print(f"   Description: {ach['description']}\n")

def update_achievement(user):
    view_achievements()
    if not achievements:
        return
    idx = int(input("Enter the achievement number to update: ")) - 1
    if 0 <= idx < len(achievements):
        ach = achievements[idx]
        if ach['user'] != user:
            print("You can only update your own achievements.\n")
            return
        ach['title'] = input(f"Enter new title [{ach['title']}]: ") or ach['title']
        ach['description'] = input(f"Enter new description [{ach['description']}]: ") or ach['description']
        ach['date'] = input(f"Enter new date [{ach['date']}]: ") or ach['date']
        ach['category'] = input(f"Enter new category [{ach['category']}]: ") or ach['category']
        save_achievements(achievements)
        print("Achievement updated successfully!\n")
    else:
        print("Invalid selection.\n")

def delete_achievement(user):
    view_achievements()
    if not achievements:
        return
    idx = int(input("Enter the achievement number to delete: ")) - 1
    if 0 <= idx < len(achievements):
        if achievements[idx]['user'] != user:
            print("You can only delete your own achievements.\n")
            return
        removed = achievements.pop(idx)
        save_achievements(achievements)
        print(f"Deleted achievement: {removed['title']}\n")
    else:
        print("Invalid selection.\n")

user = login()
if user:
    while True:
        print("=== Achievement Tracker ===")
        print("1. Add Achievement")
        print("2. View Achievements")
        print("3. Update Achievement")
        print("4. Delete Achievement")
        print("5. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_achievement(user)
        elif choice == "2":
            view_achievements()
        elif choice == "3":
            update_achievement(user)
        elif choice == "4":
            delete_achievement(user)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")