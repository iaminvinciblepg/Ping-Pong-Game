
from turtle import Turtle
class PlayerPaddle(Turtle):
    def __init__(self,x_position):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5,stretch_len=1)
        self.penup()
        self.goto(x_position,0)
    def up(self):
        newy=self.ycor()+50
        self.goto(self.xcor(),newy)
    def down(self):
        newy = self.ycor() - 50
        self.goto(self.xcor(), newy)
        

        


