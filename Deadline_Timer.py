from datetime import datetime

user_input = ""
while user_input != "exit":
    user_input = input("Enter your goal with a deadline separated by a colon (goal:dd.mm.yyyy)\nType 'exit' to quit.\n")

    if user_input == "exit":
        print("Goodbye! Program ended.")
        break

    input_list = user_input.split(":")

    if len(input_list) == 2:
        goal = input_list[0]
        deadline_str = input_list[1]

        try:
            deadline = datetime.strptime(deadline_str, "%d.%m.%Y")
            today = datetime.today()
            time_till = deadline - today

            if time_till.total_seconds() < 0:
                print(f"Oops! Your deadline for '{goal}' has already passed.")
            else:
                hours = int(time_till.total_seconds() / 60 / 60)
                print(f"Dear User! Time remaining for your goal '{goal}' is {hours} hours.")
        except ValueError:
            print("Invalid date format. Please use dd.mm.yyyy")
    else:
        print("Invalid input format. Please use 'goal:dd.mm.yyyy'")