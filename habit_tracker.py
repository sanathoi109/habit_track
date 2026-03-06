import json

FILE_NAME = "habits.json"


def load_habits():
    try:
        with open(FILE_NAME, "r") as file:
            habits = json.load(file)
    except FileNotFoundError:
        habits = {}
    return habits


def save_habits(habits):
    with open(FILE_NAME, "w") as file:
        json.dump(habits, file)


def add_habit(habits):
    habit = input("Enter habit name: ")
    habits[habit] = False
    print("Habit added!")


def view_habits(habits):
    if len(habits) == 0:
        print("No habits added yet.")
        return

    print("\nYour Habits:")
    for habit, status in habits.items():
        if status:
            print(habit, "- Completed")
        else:
            print(habit, "- Not Completed")


def complete_habit(habits):
    habit = input("Enter habit to mark complete: ")

    if habit in habits:
        habits[habit] = True
        print("Habit marked completed!")
    else:
        print("Habit not found.")


def main():

    habits = load_habits()

    while True:

        print("\nHabit Tracker")
        print("1 Add Habit")
        print("2 View Habits")
        print("3 Complete Habit")
        print("4 Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_habit(habits)

        elif choice == "2":
            view_habits(habits)

        elif choice == "3":
            complete_habit(habits)

        elif choice == "4":
            save_habits(habits)
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


main()