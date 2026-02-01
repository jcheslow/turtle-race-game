from turtle import Turtle, Screen
import random

screen = Screen()
screen.setup(width=500, height=400)
user_bet = screen.textinput("Make your bet ", "Which turtle will win the race?")
colors = ["red", "orange", "yellow", "green", "blue", "purple"]

starting_x = -225
starting_y = -100

def random_step(turtle):
    turtle.forward(random.randint(0, 10))

turtles = []
for color in colors:
    t_name = Turtle()
    t_name.shape("turtle")
    t_name.color(color)
    t_name.penup()
    t_name.goto(starting_x, starting_y)
    starting_y += 50
    turtles.append(t_name)

race_in_progress = True
winner = ""
while race_in_progress:
    for turtle in turtles:
        if race_in_progress:
            random_step(turtle)
            if turtle.xcor() > 230:
                winner = turtle
                race_in_progress = False
winner_color = winner.color()
if winner_color[0].lower() == user_bet.lower():
    print("You win!")
else:
    print("You lose!")
print(f"The winner is {winner_color[0]}")












screen.exitonclick()