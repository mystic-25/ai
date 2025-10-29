import math

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def check_winner(board):
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != ' ': return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != ' ': return board[0][i]
    if board[0][0] == board[1][1] == board[2][2] != ' ': return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != ' ': return board[0][2]
    return 'Draw' if all(' ' not in row for row in board) else None

def available_moves(board):
    return [(i, j) for i in range(3) for j in range(3) if board[i][j] == ' ']

def minimax(board, is_maximizing):
    winner = check_winner(board)
    if winner: return {'X':1, 'O':-1, 'Draw':0}[winner]
    if is_maximizing:
        max_eval = -math.inf
        for move in available_moves(board):
            board[move[0]][move[1]] = 'X'
            eval = minimax(board, False)
            board[move[0]][move[1]] = ' '
            max_eval = max(max_eval, eval)
        return max_eval
    else:
        min_eval = math.inf
        for move in available_moves(board):
            board[move[0]][move[1]] = 'O'
            eval = minimax(board, True)
            board[move[0]][move[1]] = ' '
            min_eval = min(min_eval, eval)
        return min_eval

def best_move(board):
    best_val = -math.inf
    best_move = None
    for move in available_moves(board):
        board[move[0]][move[1]] = 'X'
        move_val = minimax(board, False)
        board[move[0]][move[1]] = ' '
        if move_val > best_val:
            best_val = move_val
            best_move = move
    return best_move

def main():
    board = [[' '] * 3 for _ in range(3)]
    print("Tic-Tac-Toe: You O, AI X. Go first? (y/n)")
    user_first = input().strip().lower() == 'y'
    current_player = 'O' if user_first else 'X'
    while True:
        print_board(board)
        winner = check_winner(board)
        if winner:
            print("Draw!" if winner == 'Draw' else f"{winner} wins!")
            break
        if current_player == 'O':
            print("Your move (row col):")
            try:
                row, col = map(int, input().split())
                if not (0 <= row < 3 and 0 <= col < 3 and board[row][col] == ' '):
                    print("Invalid. Try again.")
                    continue
                board[row][col] = 'O'
            except:
                print("Invalid input.")
                continue
        else:
            print("AI's turn...")
            move = best_move(board)
            board[move[0]][move[1]] = 'X'
            print(f"AI: ({move[0]}, {move[1]})")
        current_player = 'X' if current_player == 'O' else 'O'

if __name__ == "__main__":
    main()
