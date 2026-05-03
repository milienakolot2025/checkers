from turtle import Turtle

class Figure:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.border_color = "black"
        self.fill_color = "white"
        self.visible = False
        self.t = Turtle()
        self.t.speed(10)
        self.t.hideturtle()
        self.t.penup()
    def setPosition(self, x, y):
        self.x = x
        self.y = y
    def setBorderColor(self, color):
        self.border_color = color
    def setFillColor(self, color):
        self.fill_color = color
    def show(self):
        self.visible = True
        self.t.clear()
        self.draw(self.fill_color)
        self.drawBorder(self.border_color)
    def hide(self):
        self.visible = False
        self.t.clear()
    def draw(self, color):
        pass
    def drawBorder(self, color):
        pass