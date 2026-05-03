import turtle
from board import Board

def main():
    screen = turtle.Screen()
    screen.setup(600, 600)

    board = Board()
    board.create_board()
    board.create_checkers()

    screen.listen()
    screen.onclick(board.handle_click)

    turtle.done()

if __name__ == "__main__":
    main()