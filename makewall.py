import turtle
from turtle import Turtle

POSITIONSW1 = [(-760, 0), (-760, -20), (-760, 20), (-760, 40), (-760, 40)]
POSITIONSW2 = [(750, 0), (750, -20), (750, 20), (750, 40), (750, 40)]

m = [(-760,430)]


class MakeWall(Turtle):
    def __init__(self):
        super().__init__()
        self.walls1 = []
        self.walls2 = []


        for wall in range(4):
            new_wall = Turtle('square')
            new_wall.color("white")
            new_wall.penup()
            new_wall.goto(POSITIONSW1[wall])
            self.walls1.append(new_wall)

        for wall in range(4):
            new_wall = Turtle('square')
            new_wall.color("white")
            new_wall.penup()
            new_wall.goto(POSITIONSW2[wall])
            self.walls2.append(new_wall)

    def reverse_move(self):

        for wall in range(3,0,1):
            new_x =self.walls1[wall-1]
            new_y = self.walls1[wall-1]
            self.walls1[wall].goto(new_x, new_y)
        self.walls1[0].forward(100)

        for wall in range(3,0,1):
            new_x = self.walls2[wall-1]
            new_y = self.walls2[wall-1]
            self.walls2[wall].goto(new_x, new_y)
        self.walls2[0].forward(10)






