class GuessingGame():

    def __init__(self, answer):
        self.answer = answer
        self.solved = False
        
    def guess(self, guess):
        if guess < self.answer:
            return "low"
        if guess > self.answer:
            return "high"
        if guess == self.answer:
            self.solved = True
            return "correct"
        
game = GuessingGame(100)

print(game.guess(2), game.solved)
print(game.guess(13), game.solved)
print(game.guess(700), game.solved)
print(game.guess(100), game.solved)
print(game.solved)