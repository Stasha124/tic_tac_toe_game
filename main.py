import random

board_list = [" " for _ in range(10)]

def get_board(board):
    print('\n')
    print(board[7] + '|' + board[8] + '|' + board[9])
    print('-+-+-')
    print(board[4] + '|' + board[5] + '|' + board[6])
    print('-+-+-')
    print(board[1] + '|' + board[2] + '|' + board[3])
    print('\n')

def is_space_free(position):
    return board_list[position] == " "

def is_winner(bo, le):
    return ((bo[7] == le and bo[8] == le and bo[9] == le) or
            (bo[4] == le and bo[5] == le and bo[6] == le) or
            (bo[1] == le and bo[2] == le and bo[3] == le) or
            (bo[7] == le and bo[4] == le and bo[1] == le) or
            (bo[8] == le and bo[5] == le and bo[2] == le) or
            (bo[9] == le and bo[6] == le and bo[3] == le) or
            (bo[7] == le and bo[5] == le and bo[3] == le) or
            (bo[9] == le and bo[5] == le and bo[1] == le))

def get_player_move():
    while True:
        try:
            move = int(input("Enter your move (1–9): "))
            if move in range(1,10) and is_space_free(move):
                return move
            else:
                print("Invalid move — try again.")
        except:
            print("Invalid input — enter a number from 1 to 9.")

def get_opponent_move():
    possible_moves = [i for i in range(1,10) if board_list[i] == " "]
    return random.choice(possible_moves) if possible_moves else 0

def is_board_full(board):
    return board.count(" ") == 1

def main_game():
    global board_list
    board_list = [" " for _ in range(10)]   # RESET BOARD HERE

    print("Welcome to Tic Tac Toe!")
    print("Board positions:")
    get_board([' ', '1','2','3','4','5','6','7','8','9'])

    while not is_board_full(board_list):
        player_move = get_player_move()
        board_list[player_move] = 'X'

        if is_winner(board_list, 'X'):
            get_board(board_list)
            print("Congratulations! You (X) won!")
            break

        if is_board_full(board_list):
            get_board(board_list)
            print("Game is a tie!")
            break

        opponent_move = get_opponent_move()
        board_list[opponent_move] = 'O'

        print(f"Computer chose position: {opponent_move}")
        get_board(board_list)

        if is_winner(board_list, 'O'):
            print("Computer (O) wins!")
            break

    # Ask for replay
    user_choice = input('Do you want to play again? (Y/N): ').lower()
    if user_choice == 'y':   # FIXED
        main_game()
    else:
        print("Thank you for playing!")

if __name__ == "__main__":
    main_game()
