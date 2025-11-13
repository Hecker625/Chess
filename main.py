import chess
import random

board = chess.Board()

def print_board_with_coords(board):
    # print each rank from 8 down to 1
    for rank in range(7, -1, -1):
        row = f"{rank+1} "  # rank number
        for file in range(8):
            square = chess.square(file, rank)
            piece = board.piece_at(square)
            row += piece.symbol() if piece else "."
            row += " "
        print(row)
    print("  a b c d e f g h")  # file letters at the bottom
    print()

# main game loop
while not board.is_game_over():
    print_board_with_coords(board)
    if board.turn == chess.WHITE:
        move = input("Your move: ")
        try:
            board.push_san(move)
        except:
            print("Illegal move! Try again.")
    else:
        move = random.choice(list(board.legal_moves))
        print("Computer plays:", move)
        board.push(move)

print_board_with_coords(board)
print("Game over:", board.result())
