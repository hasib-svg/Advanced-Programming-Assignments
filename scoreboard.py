from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.color('white')

        self.r_player = 0
        self.l_player = 0
        self.update()

    def update(self):
        self.clear()

        self.goto(100, 200)
        self.write(f'{self.r_player}', font=('courier', 90, 'bold'))

        self.goto(-100, 200)
        self.write(f'{self.l_player}', font=('courier', 90, 'bold'))

    def r_player_number(self):
        self.r_player =+1
        self.update()

    def l_player_number(self):
        self.l_player =+1
        self.update()


