import turtle as t

# 初始化屏幕
screen = t.Screen()
screen.title("Pong Game")
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.cv._rootwindow.resizable(False, False)

# 球拍
paddle = t.Turtle()
paddle.speed(0)
paddle.shape("square")
paddle.color("white")
paddle.shapesize(stretch_wid=1, stretch_len=5)
paddle.penup()
paddle.goto(0, -250)

# 球
ball = t.Turtle()
ball.speed(40)
ball.shape("circle")
ball.color("red")
ball.penup()
ball.dx = 2
ball.dy = -2

# 移动球拍
def move_left():
    x = paddle.xcor()
    if x > -350:
        paddle.setx(x - 20)

def move_right():
    x = paddle.xcor()
    if x < 350:
        paddle.setx(x + 20)

# 键盘监听
screen.listen()
screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")

# 游戏主循环

while True:
    screen.update()
    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    # 边界检测
    if ball.xcor() > 390 or ball.xcor() < -390:
        ball.dx *= -1
    if ball.ycor() > 290:
        ball.dy *= -1
    if ball.ycor() < -240 and (paddle.xcor() - 50 < ball.xcor() < paddle.xcor() + 50):
        ball.dy *= -1
    if ball.ycor() < -290:  # 游戏结束
        ball.goto(0, 0)
        ball.dy *= -1

t.mainloop()