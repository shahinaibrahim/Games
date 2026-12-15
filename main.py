import turtle
import time
from turtle import Turtle,Screen

import score_board
from snake import Snake
from food import Food
from score_board import Scoreboard


screen = Screen()
screen.setup(width=600,height=600)
screen.bgcolor("black")
screen.title("Snake Game")
is_game_on=True
screen.tracer(0)

snake = Snake()
food = Food()
score=Scoreboard()


screen.listen()
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")




while is_game_on:
    screen.update()
    time.sleep(0.2)

    snake.move()
    #snake eating food
    if snake.head.distance(food) < 15:
        food.refresh()
        snake.extend_segment()
        score.increase_score()

    #Game_over
    #Collision with wall
    if snake.head.xcor()>280 or snake.head.xcor()<-280 or snake.head.ycor()>280 or snake.head.ycor()<-280:
        score.game_over()
        snake.blink(screen)
        score.reset_score()

        is_game_on=False
    #collision with tail
    for seg in snake.segment[1:]:
        if snake.head.distance(seg) < 15:
            score.game_over()
            snake.blink(screen)
            score.reset_score()
            is_game_on=False








screen.exitonclick()