import turtle
import time
import random

screen = turtle.Screen()
screen.setup(400, 400)
screen.title("Змейка")
screen.bgcolor("black")
screen.tracer(0)

head = turtle.Turtle()
head.shape("square")
head.color("green")
head.penup()

food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

tail = []                 # список сегментов хвоста
score = 0
direction = "stop"

def go_up():
    global direction
    if direction != "down":
        direction = "up"

def go_down():
    global direction
    if direction != "up":
        direction = "down"

def go_left():
    global direction
    if direction != "right":
        direction = "left"

def go_right():
    global direction
    if direction != "left":
        direction = "right"

screen.listen()
screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")
screen.onkey(go_left, "Left")
screen.onkey(go_right, "Right")

while True:
    # 1. хвост ползёт за головой: каждый сегмент встаёт на место предыдущего
    for i in range(len(tail) - 1, 0, -1):
        x = tail[i - 1].xcor()
        y = tail[i - 1].ycor()
        tail[i].goto(x, y)
    if len(tail) > 0:
        tail[0].goto(head.xcor(), head.ycor())

    # 2. двигаем голову
    if direction == "up":
        head.sety(head.ycor() + 20)
    if direction == "down":
        head.sety(head.ycor() - 20)
    if direction == "left":
        head.setx(head.xcor() - 20)
    if direction == "right":
        head.setx(head.xcor() + 20)

    # 3. съели еду?
    if head.distance(food) < 20:
        food.goto(random.randint(-9, 9) * 20, random.randint(-9, 9) * 20)
        segment = turtle.Turtle()
        segment.shape("square")
        segment.color("lightgreen")
        segment.penup()
        segment.goto(1000, 1000)    # прячем за экраном
        tail.append(segment)
        score = score + 1
        screen.title("Змейка · Очки: " + str(score))

    # 4. врезались в стену?
    if abs(head.xcor()) > 190 or abs(head.ycor()) > 190:
        break

    # 5. врезались в свой хвост?
    crashed = False
    for segment in tail[1:]:
        if head.distance(segment) < 10:
            crashed = True
    if crashed:
        break

    screen.update()
    time.sleep(0.15)

screen.title("Игра окончена! Очки: " + str(score))
screen.update()
turtle.done()
