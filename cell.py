from figure import Figure
class Cell(Figure):
    SIZE = 60
    def draw(self, color):
        self.t.goto(self.x, self.y)
        self.t.color(color)
        self.t.begin_fill()
        for _ in range(4):
            self.t.forward(self.SIZE)
            self.t.right(90)
        self.t.end_fill()
    def drawBorder(self, color):
        self.t.goto(self.x, self.y)
        self.t.pencolor(color)
        for _ in range(4):
            self.t.forward(self.SIZE)
            self.t.right(90)