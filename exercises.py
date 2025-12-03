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
        self.scores = {'X': 0, 'O': 0, 'Ties': 0}

    def print_board(self):
        b = self.board
        print(f"""
        A   B   C
    1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
        ----------
    2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
        ----------
    3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)
    
    def print_massage(self):
        if self.tie:
            print("Tie game!")
        elif self.winner:
            print(f"{self.winner} wins the game!")
        else:
            print(f"It's player {self.turn}'s turn!")

    def render(self):
        self.print_board()
        self.print_massage()

    def get_move(self):
        while True:
            move = input("Enter a valid move (example: A1): ").lower()
            if move in self.board:
                if self.board[move] is None:
                    self.board[move] = self.turn
                    break
                else:
                    print("That space is already taken! Try again.")
            else:
                print("Invalid input! Please enter a valid move (e.g., A1, B2, C3).")

    def check_for_winner(self):
        winning_combos = [
            ['a1', 'b1', 'c1'],
            ['a2', 'b2', 'c2'],
            ['a3', 'b3', 'c3'],
            
            ['a1', 'a2', 'a3'],
            ['b1', 'b2', 'b3'],
            ['c1', 'c2', 'c3'],

            ['a1', 'b2', 'c3'],
            ['a3', 'b2', 'c1']
        ]
        for combo in winning_combos:
            if (self.board[combo[0]] and 
                self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]]):
                self.winner = self.turn
                return
            
    def check_for_tie(self):
        if all(value is not None for value in self.board.values()):
            if not self.winner:
                self.tie = True

    def switch_turn(self):    
        turn_switcher = {'X': 'O', 'O': 'X'}
        self.turn = turn_switcher[self.turn]
    
    def reset_game(self):
        self.turn = 'X'
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
        }

    def update_scores(self):
        if self.winner:
            self.scores[self.winner] += 1
        elif self.tie:
            self.scores['Ties'] += 1

    def print_scores(self):
        print("\n=== GAME RECORDS ===")
        print(f"Player X wins: {self.scores['X']}")
        print(f"Player O wins: {self.scores['O']}")
        print(f"Ties: {self.scores['Ties']}")
        print("====================\n")

    def play_again(self):
        while True:
            response = input("Would you like to play again? (yes/no): ").lower()
            if response in ['yes', 'y']:
                return True
            elif response in ['no', 'n']:
                return False
            else:
                print("Please enter 'yes' or 'no'.")
    
    def play_game(self):
        print("Shall we play a game?")
        print("Welcome to Tic-Tac-Toe!\n")
        
        playing = True
        
        while playing:
            while not self.winner and not self.tie:
                self.render()
                self.get_move()
                self.check_for_winner()
                self.check_for_tie()
                
                if not self.winner and not self.tie:
                    self.switch_turn()
            
            self.render()
            
            self.update_scores()
            
            self.print_scores()
            
            if self.play_again():
                self.reset_game()
            else:
                print("Thanks for playing! Goodbye!")
                playing = False


if __name__ == "__main__":
    game_instance = Game()
    game_instance.play_game()