from figure import Figure
class Checker(Figure):
    RADIUS = 25
    def __init__(self, color, row, col):
        super().__init__()
        self.color = color
        self.row = row
        self.col = col
        self.selected = False
    def draw(self, color):
        self.t.goto(self.x, self.y - self.RADIUS)
        self.t.color(color)
        self.t.begin_fill()
        self.t.circle(self.RADIUS)
        self.t.end_fill()
    def drawBorder(self, color):
        self.t.goto(self.x, self.y - self.RADIUS)
        self.t.pencolor(color)
        self.t.circle(self.RADIUS)
    def select(self):
        self.selected = True
        self.setBorderColor("green")
        self.show()
    def deselect(self):
        self.selected = False
        self.setBorderColor("black")
        self.show()