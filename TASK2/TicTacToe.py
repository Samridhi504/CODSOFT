from AI import best_move, check_winner, check_tie

def display_board(cells):
    for row in [cells[i:i+3] for i in range(0, 9, 3)]:
        print('| ' + ' | '.join(row) + ' |')

def start_game():
    while True:   
        cells = [' '] * 9
        active_player = 'X'

        print("\nCells positions are numbered like this:")
        print(" 0 | 1 | 2 ")
        print("---|---|---")
        print(" 3 | 4 | 5 ")
        print("---|---|---")
        print(" 6 | 7 | 8 ")
        print("You are X, AI is O\n")

        while True:
            display_board(cells)

            if active_player == 'X':
                try:
                    position = int(input("Enter your move (0-8): "))
                    if position < 0 or position > 8 or cells[position] != ' ':
                        print("Invalid move!! Try again.")
                        continue
                except ValueError:
                    print("Invalid input! Please enter a number 0-8.")
                    continue
            else:
                print("AI is making its move...")
                position = best_move(cells)

            cells[position] = active_player

            if check_winner(cells, active_player):
                display_board(cells)
                print(f"{active_player} wins!!")
                break
            elif check_tie(cells):
                display_board(cells)
                print("It's a tie.")
                break

            active_player = 'O' if active_player == 'X' else 'X'

        
        choice = input("\nDo you want to play again? (y/n): ").strip().lower()
        if choice != 'y':
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    start_game()
