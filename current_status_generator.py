# Current Status Generator
# Version 3.0

def check_status():
    status = input("\nAre you currently active? (True/False/Yes/No/1/0): ").strip().lower()
    if status in ("true", "yes", "1"):
        
        print("\nYou are currently online.")

    elif status in ("false", "no", "0"):
        
        print("\nYou are currently offline.")

    else:
        
        print(
            "\nInvalid input! Please enter "
            "True, False, Yes, No, 1 or 0."
        )


def main():

    while True:
        print("\n===== CURRENT STATUS GENERATOR =====")
        print("1. Check Current Status")
        print("2. Exit")

        choice = input("\nEnter your choice (1/2): ").strip()

        if choice == "1":
            check_status()

        elif choice == "2":
            print("\nThank you for using Current Status Generator!")
            print("Program closed successfully.")
            break

        else:
            print("\nInvalid choice! Please select 1 or 2.")


# Start the program
if __name__ == "__main__":
    main()