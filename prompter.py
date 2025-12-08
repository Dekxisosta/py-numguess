# Prompts for an integer input along a set range
def get_int_with_range(inputType: str, min: int, max: int):
    while True:
        try:
            choice = int(input(f"Enter {inputType}: "))
            if min<= choice <= max:
                return choice
            else:
                raise ValueError()
        except ValueError:
            print("Invalid input. Must be 0-1")

# Prompts for an integer input
def get_int(inputType: str):
    while True:
        try:
            return int(input(f"Enter {inputType}: "))
        except ValueError:
            print("Invalid input. Please try again")
            
# Prompts for string input
def get_str(inputType: str):
    while True:
        try:
            return str(input(f"Enter {inputType}: ")).strip
        except ValueError:
            print("Invalid input. Please try again")
