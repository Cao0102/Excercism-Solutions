from enum import Enum

class GameStatus(Enum):
    LOSE = 0
    ONGOING = 1
    WIN = 2

class GameOverError(RuntimeError):
    pass

class SaveTheCow:
    def __init__(self, s=""):
        self.s = s
        self.remaining_guesses = 9
        self.masked = ["_"] * len(s)
        self.status = GameStatus.ONGOING

    def guess(self, c):
        if self.status != GameStatus.ONGOING:
            raise GameOverError("You cannot guess after the game is over.")
        instances = []
        for i, j in enumerate(self.s):
            if j == c and self.masked[i] == "_":
                instances.append(i)
        if not instances:
            self.remaining_guesses -= 1
            if self.remaining_guesses < 0:
                self.remaining_guesses = 0
                self.status = GameStatus.LOSE
            return
        for i in instances:
            self.masked[i] = c
        if "_" not in self.masked:
            self.status = GameStatus.WIN

    def get_masked_word(self):
        return "".join(self.masked)

    def get_status(self):
        return self.status
