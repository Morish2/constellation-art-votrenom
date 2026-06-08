import turtle
import random

turtle.bgcolor("black")
turtle.speed(0)
turtle.hideturtle()   # cache la flèche

turtle.tracer(0)      # accélère le dessin

# étoiles aléatoires
for i in range(40):
    x = random.randint(-300, 300)
    y = random.randint(-300, 300)

    turtle.penup()
    turtle.goto(x, y)
    turtle.color("white")
    turtle.dot(5)

# constellation
etoiles = [(-100,-50), (-50,50), (0,-20), (50,60), (100,-40)]

turtle.color("yellow")

for etoile in etoiles:
    turtle.penup()
    turtle.goto(etoile)
    turtle.dot(10)

# relier
turtle.penup()
turtle.goto(etoiles[0])
turtle.pendown()

for etoile in etoiles:
    turtle.goto(etoile)

turtle.update()   # affiche tout d'un coup
turtle.done()