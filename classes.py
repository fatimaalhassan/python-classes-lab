class Game:
    def __init__(self):
        self.turn = "X"
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }
        self.scores = {'X': 0, 'O': 0}  # Track wins

    def print_board(self):
        print()
        print(f"  1   2   3")
        print(f"a {self.board['a1']} | {self.board['b1']} | {self.board['c1']}")
        print(" ---+---+---")
        print(f"b {self.board['a2']} | {self.board['b2']} | {self.board['c2']}")
        print(" ---+---+---")
        print(f"c {self.board['a3']} | {self.board['b3']} | {self.board['c3']}")
        print()

    def print_message(self):
        if self.tie:
            print("Tie game!")
        elif self.winner:
            print(f"{self.winner} wins the game!")
        else:
            print(f"It's player {self.turn}'s turn!")

    def render(self):
        self.print_board()
        self.print_message()

    def get_move(self):
        valid_keys = set(self.board.keys())
        while True:
            move = input("Enter a valid move (example: A1): ").strip().lower()
            if move not in valid_keys:
                print("Invalid cell. Try again (e.g., A1, b2, c3).")
                continue
            if self.board[move] is not None:
                print("Cell already taken. Choose another one.")
                continue
            return move

    def place_piece(self, move):
        self.board[move] = self.turn

    def check_for_winner(self):
        b = self.board
        combos = [
            ("a1", "b1", "c1"),
            ("a2", "b2", "c2"),
            ("a3", "b3", "c3"),
            ("a1", "a2", "a3"),
            ("b1", "b2", "b3"),
            ("c1", "c2", "c3"),
            ("a1", "b2", "c3"),
            ("a3", "b2", "c1"),
        ]
        for x, y, z in combos:
            if b[x] and b[x] == b[y] == b[z]:
                self.winner = b[x]
                self.scores[self.winner] += 1
                return True
        return False

    def check_for_tie(self):
        if all(value is not None for value in self.board.values()) and not self.winner:
            self.tie = True
            return True
        return False

    def switch_turn(self):
        self.turn = "O" if self.turn == "X" else "X"

    def reset_game(self):
        self.turn = "X"
        self.tie = False
        self.winner = None
        self.board = {k: None for k in self.board}

    def play_game(self):
        print("Welcome to Tic-Tac-Toe!")
        while True:
            self.reset_game()
            while not self.winner and not self.tie:
                self.render()
                move = self.get_move()
                self.place_piece(move)
                self.check_for_winner()
                self.check_for_tie()
                if not self.winner and not self.tie:
                    self.switch_turn()
            self.render()
            print(f"Score: X={self.scores['X']} | O={self.scores['O']}")
            play_again = input("Do you want to play again? (y/n): ").strip().lower()
            if play_again != 'y':
                print("Thanks for playing!")
                break


if __name__ == "__main__":
    game = Game()
    game.play_game()