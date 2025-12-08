import ansi
from textwrap import dedent

def show_main_menu():
    menu = f"""
        =====------------------++
        {ansi.YELLOW + ansi.REVERSE} Number guessing game! {ansi.RESET}
        ===--------------------++
        [1] Play!
        [2] Set Player Name
        [3] Set Player Color
        [0] Quit
    """
    print(dedent(menu))

def show_color_menu():
    menu = f"""
        =====------------------++
        {ansi.YELLOW + ansi.REVERSE} Number guessing game : Color Setting {ansi.RESET}
        ===--------------------++
        [1] Change to Blue!
        [2] Change to Red!
        [3] Change to Yellow!
        [4] Change to White!
        [0] Back
    """
    print(dedent(menu))
