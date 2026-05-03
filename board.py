from cell import Cell
from checker import Checker

class Board:
    def __init__(self):
        self.cells = []
        self.checkers = []
        self.current_player = "white"
        self.selected_checker = None

    def create_board(self):
        start_x = -240
        start_y = 240

        for row in range(8):
            for col in range(8):
                cell = Cell()

                x = start_x + col * Cell.SIZE
                y = start_y - row * Cell.SIZE

                cell.setPosition(x, y)

                if (row + col) % 2 == 0:
                    cell.setFillColor("white")
                else:
                    cell.setFillColor("gray")

                cell.show()
                self.cells.append(cell)

    def create_checkers(self):
        for row in range(3):
            for col in range(8):
                if (row + col) % 2 == 1:
                    self.add_checker("black", row, col)

        for row in range(5, 8):
            for col in range(8):
                if (row + col) % 2 == 1:
                    self.add_checker("white", row, col)

    def add_checker(self, color, row, col):
        checker = Checker(color, row, col)

        x = -240 + col * Cell.SIZE + 30
        y = 240 - row * Cell.SIZE - 30

        checker.setPosition(x, y)
        checker.setFillColor(color)
        checker.show()

        self.checkers.append(checker)

    def handle_click(self, x, y):
        # вибір шашки
        for checker in self.checkers:
            if abs(checker.x - x) < 30 and abs(checker.y - y) < 30:
                if checker.color == self.current_player:

                    if self.selected_checker:
                        self.selected_checker.deselect()

                    checker.select()
                    self.selected_checker = checker
                    return

        # рух
        if self.selected_checker:
            new_col = int((x + 240) // Cell.SIZE)
            new_row = int((240 - y) // Cell.SIZE)

            if self.is_valid_move(self.selected_checker, new_row, new_col):
                self.move_checker(self.selected_checker, new_row, new_col)
                self.switch_player()

    def is_valid_move(self, checker, row, col):
        if checker.color == "white":
            return row == checker.row - 1
        else:
            return row == checker.row + 1

    def move_checker(self, checker, row, col):
        checker.row = row
        checker.col = col

        x = -240 + col * Cell.SIZE + 30
        y = 240 - row * Cell.SIZE - 30

        checker.setPosition(x, y)
        checker.show()
        checker.deselect()

        self.selected_checker = None

    def switch_player(self):
        if self.current_player == "white":
            self.current_player = "black"
        else:
            self.current_player = "white"