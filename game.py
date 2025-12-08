import random, ui, ansi
from player import Player
from prompter import get_int
from prompter import get_int_with_range
from prompter import get_str

p = Player("Dekxi")

def main():
    while True:
        ui.show_main_menu()
        match get_int_with_range("menu choice", 0, 3):
            case 1:
                run_game()
            case 2:
                change_player_name()
            case 3:
                change_player_color()
            case 0:
                print("Thank you for playing! - dekxi")
                return
    
def change_player_name():
    global p
    p.name = get_str("new name")
    print(f"Successfully changed name to {p.name}")

def show_total_wins():
    print(f"Total wins so far: {p.wins}")

def change_player_color():
    while True:
        ui.show_color_menu()
        match get_int_with_range("menu choice", 0, 4):
                case 1:
                    p.color = ansi.BLUE
                case 2:
                    p.color = ansi.RED
                case 3:
                    p.color = ansi.YELLOW
                case 4:
                    p.color = ansi.WHITE
                case 0:
                    return

def run_game():
    global p
    counter = 0
    correct = False
    min = 0
    max = 20
    threshold = 9
    hiddenNum = random.randint(min, max)
    print("Try and guess the number!")
    while not correct:
        counter+=1
        print(f"{p.get_title()} | {p.name} | {p.wins} | Turns: {counter}")
        guess = get_int("guess")

        distance = abs(guess-hiddenNum)
        if distance == 0:
            p.wins += 1
            correct = True
            print("\n" + p.get_title() + f" {p.name} {p.win_text}")
            print(f"Number of wins so far: {p.wins}")

        elif distance <= (max-min)/threshold :
            print(f"{p.name}... You're so hot right now\n")

        elif distance <= (max-min)/(threshold/2) :
            print(f"{p.name}\'s getting warm\n")
        else:
            print(f"{p.name}\'s chillin\'!\n")

# Runs the game
main()

