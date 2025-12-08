from dataclasses import dataclass
import ansi

@dataclass
class Player:
    name: str
    title: str = "Newbie"
    win_text = "valiantly dominated other players!"
    wins: int = 0
    color: str = "\u001B[90m"
    
    def get_title(self):
        return (f"{self.color + ansi.REVERSE + f" {self.title} " + ansi.RESET}")