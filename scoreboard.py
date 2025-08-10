from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Courier", 50, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.l_score = 0
        self.r_score = 0
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.goto(-100, 200)
        self.write(self.l_score, align=ALIGNMENT, font=FONT)
        self.goto(100, 200)
        self.write(self.r_score, align=ALIGNMENT, font=FONT)

    def l_point(self):
        self.l_score += 1
        self.update_scoreboard()

    def r_point(self):
        self.r_score += 1
        self.update_scoreboard()

    """def check_winner(self):
        self.color("white")
        self.penup()
        self.hideturtle()
        if self.l_score == 3:
            self.write(f"Player 1 Wins !", align=ALIGNMENT, font=FONT)
        elif self.r_score == 3:
            self.write(f"Player 2 Wins !", align=ALIGNMENT, font=FONT)
        return self.l_score or self.r_score"""

    def check_winner(self):
        self.goto(0, 0)
        self.color("white")
        self.penup()
        self.hideturtle()
        if self.l_score == 3:
            self.write(f"Player 1 Wins !", align=ALIGNMENT, font=("Courier", 25, "bold"))
            return "Player 1 Wins!"
        elif self.r_score == 3:
            self.write(f"Player 2 Wins !", align=ALIGNMENT, font=("Courier", 25, "bold"))
            return "Player 2 Wins!"
        else:
            return None  # No winner yet
