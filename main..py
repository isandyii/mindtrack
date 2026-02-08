from datetime import date

FILE_NAME = "HUMEN_data.csv"


def savedata(sleep, work, mood, stress):
    today = date.today()
    with open(FILE_NAME, "a") as f:
        f.write(f"{today},{sleep},{work},{mood},{stress}\n")
    print("DATA SAVED!!".center(50))


def display_message(stress, sleep, work, mood):
    print("RESULT".center(50, "-"))

    if stress >= 15:
        print("HIGH STRESS! Please rest and relax.")
    elif stress >= 8:
        print("MEDIUM STRESS! Take care of yourself!")
    else:
        print("You are doing well!")

    if sleep <= 6:
        print("Advice: Try to sleep at least 7–8 hours.")
    if work >= 8:
        print("Advice: Take breaks and reduce work pressure.")
    if mood <= 2:
        print("Advice: Do something you enjoy or talk to someone.")


def show_average_stress():
    stress_list = []

    try:
        with open(FILE_NAME, "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) >= 5:
                    stress_list.append(int(parts[4]))
    except FileNotFoundError:
        print("NO DATA FOUND!".center(50))
        return

    if not stress_list:
        print("EMPTY DATA...!".center(50))
    else:
        avg = sum(stress_list) / len(stress_list)
        print("AVERAGE STRESS -", round(avg, 2))


def display_data():
    try:
        with open(FILE_NAME, "r") as f:
            data = f.read()
            if data:
                print(data)
            else:
                print("EMPTY DATA...!".center(50))
    except FileNotFoundError:
        print("NO DATA FOUND!".center(50))


def insert_data():
    while True:
        try:
            sleep = int(input("How many hours did you sleep? (0-10): "))
            if 0 <= sleep <= 10:
                work = int(input("How many hours did you work today?: "))
                if work >= 0:
                    mood = int(input("Mood (1-Sad, 5-Happy): "))
                else:
                    print("INVALID WORKING HOURS!")
                    continue

                if 1 <= mood <= 5:
                    stress = (10 - sleep) + work + (5 - mood)
                    display_message(stress, sleep, work, mood)
                    savedata(sleep, work, mood, stress)
                    break
                else:
                    print("INVALID MOOD NUMBER!")
            else:
                print("INVALID SLEEPING HOURS!")
        except ValueError:
            print("INVALID INPUT! Enter numbers only.")


def reset_data():
    with open(FILE_NAME, "w") as f:
        f.write("")
    print("DATA RESET!".center(50, "-"))


def last_7_days_average():
    stress_list = []

    try:
        with open(FILE_NAME, "r") as f:
            data_list = f.readlines()[-7:]
    except FileNotFoundError:
        print("NO DATA FOUND!".center(50))
        return

    for line in data_list:
        parts = line.strip().split(",")
        if len(parts) >= 5:
            stress_list.append(int(parts[4]))

    if not stress_list:
        print("EMPTY DATA...!".center(50))
    else:
        avg = sum(stress_list) / len(stress_list)
        print("LAST 7 DAY AVERAGE STRESS".center(50, "-"))
        print("AVERAGE STRESS -", round(avg, 2))
        if len(data_list) < 7:
            print("(Using available data)")


def highest_stress_day():
    max_stress = -1
    max_record = None

    try:
        with open(FILE_NAME, "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) >= 5:
                    stress = int(parts[4])
                    if stress > max_stress:
                        max_stress = stress
                        max_record = parts
    except FileNotFoundError:
        print("NO DATA FOUND!".center(50))
        return

    if max_record:
        print("HIGHEST STRESS RECORD".center(50, "-"))
        print(f"DATE: {max_record[0]}")
        print(f"SLEEP: {max_record[1]}")
        print(f"WORK: {max_record[2]}")
        print(f"MOOD: {max_record[3]}")
        print(f"STRESS: {max_record[4]}")
    else:
        print("NO DATA AVAILABLE.")


def stress_graph():
    try:
        with open(FILE_NAME, "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) >= 5:
                    stars = "*" * int(parts[4])
                    print(f"{parts[0]} | {stars} ({parts[4]})")
    except FileNotFoundError:
        print("NO DATA FOUND!".center(50))


while True:
    print("HUMAN LIFE CHECK".center(50, "-"))
    print("1. Insert data")
    print("2. Display data")
    print("3. Display average stress")
    print("4. Reset data")
    print("5. Last 7 days average stress")
    print("6. Show highest stress record")
    print("7. Show stress graph")
    print("8. Exit")

    try:
        choice = int(input("Enter the choice: "))
    except ValueError:
        print("INVALID INPUT!")
        continue

    match choice:
        case 1:
            insert_data()
        case 2:
            display_data()
        case 3:
            show_average_stress()
        case 4:
            confirm = input("Are you sure? (Y/N): ").upper()
            if confirm == "Y":
                reset_data()
        case 5:
            last_7_days_average()
        case 6:
            highest_stress_day()
        case 7:
            stress_graph()
        case 8:
            print("GOOD BYE!")
            break
        case _:
            print("INVALID CHOICE")
