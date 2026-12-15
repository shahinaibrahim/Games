from turtle import Turtle
import time
STARTING_POSITIONS = [(60,250),(40,250),(20,250),(0,250),(-20,250),(-40,250)]
#[(0, 0), (-20, 0), (-40, 0)]
MOVE_DISTANCE = 10
MOVE_DISTANCE=20
UP=90
DOWN=270
RIGHT=0
LEFT=180
class Snake:

    def __init__(self):
        self.segment = []
        self.create_snake()
        self.head=self.segment[0]

    def create_snake(self):

        for position in STARTING_POSITIONS:
            self.add_segment(position)


    def add_segment(self,position):
        new_segment = Turtle()
        new_segment.shape("square")
        new_segment.color("white")
        new_segment.penup()
        new_segment.goto(position)
        self.segment.append(new_segment)

    def extend_segment(self):
        self.add_segment(self.segment[-1].position())




    def move(self):
        for seg_num in range(len(self.segment) - 1, 0, -1):
            x_new = self.segment[seg_num - 1].xcor()
            y_new = self.segment[seg_num - 1].ycor()
            self.segment[seg_num].goto(x_new, y_new)
        self.segment[0].forward(MOVE_DISTANCE)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)
    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)
    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)
    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def blink(self, screen, times=4, speed=0.25):
        for _ in range(times):
            for seg in self.segment:
                seg.hideturtle()
            screen.update()
            time.sleep(speed)

            for seg in self.segment:
                seg.showturtle()
            screen.update()
            time.sleep(speed)



