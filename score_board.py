from turtle import Turtle
ALIGNMENT="center"
FONT=("Arial",15,"normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("white")
        self.penup()
        self.goto(0,270)
        self.hideturtle()
        self.update_score()

    def update_score(self):
        self.write(f"Score:{self.score}",True,align="center",font=("Arial",15,"normal"))



    def increase_score(self):
        self.score += 1
        self.clear()
        self.update_score()

    def game_over(self):
        self.color("white")
        self.penup()
        self.goto(0, 0)
        self.hideturtle()
        self.write("GAME OVER",True,align=ALIGNMENT,font=(FONT))



