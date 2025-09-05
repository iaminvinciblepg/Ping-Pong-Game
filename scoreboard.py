from turtle import Turtle
class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.color("white")
        self.penup()
        self.l_score=0
        self.r_score=0
        self.update_scoreboard()
    def update_scoreboard(self):
        self.clear()
        self.goto(-90,190)
        self.write(arg=self.l_score,align="center",font=("Ariel",80,"bold"))
        self.goto(90,190)
        self.write(arg=self.r_score,align="center",font=("Ariel",80,"bold"))



