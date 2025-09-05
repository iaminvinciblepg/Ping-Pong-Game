#classes
    # class equipment--attributes-bat,ball,net  Functions-move bat,move ball
    # class scoreboard--
    #detect collision with paddle,bottom if screen and when it leaves the window
from turtle import Screen
from paddles import PlayerPaddle
from ball import Ball
from scoreboard import ScoreBoard
import time

screen=Screen()
screen.bgcolor("black")
screen.setup(width=800,height=600)
screen.title("Pong")
screen.tracer(0)

r_paddle=PlayerPaddle(350)
l_paddle=PlayerPaddle(-350)
ball=Ball()
scoreboard=ScoreBoard()

screen.listen()
screen.onkey(r_paddle.up,"Up")
screen.onkey(r_paddle.down,"Down")
screen.onkey(l_paddle.up,"w")
screen.onkey(l_paddle.down,"s")

game_on=True
while game_on:
    time.sleep(0.1)
    screen.update()
    ball.move()
    # Collision with wall
    if ball.ycor()>280 or ball.ycor()<-280:
        ball.bounce_y()
    #  Collision with paddle
    if ball.distance(r_paddle)<50 and ball.xcor()>330 or ball.distance(l_paddle)<50 and ball.xcor()<-330:
        ball.bounce_x()
    #Out of bounds
    if ball.xcor()>380:
        ball.reset()
        scoreboard.l_score+=1
        scoreboard.update_scoreboard()
    if ball.xcor()<-380:
        ball.reset()
        scoreboard.r_score+=1
        scoreboard.update_scoreboard()



screen.exitonclick()