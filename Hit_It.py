from turtle import *

class Sprite(Turtle):
    def __init__(self, x, y, step=10, f_shape='circle', f_color='orange'):
        super().__init__()
        self.penup()
        self.goto(x, y)
        self.color(f_color)
        self.shape(f_shape)
        self.step = step
        self.speed(0)
    
    def move_up(self):
        self.goto(self.xcor(), self.ycor() + self.step)

    def move_down(self):
        self.goto(self.xcor(), self.ycor() - self.step)

    def move_left(self):
        self.goto(self.xcor() + self.step, self.ycor())

    def move_right(self):
        self.goto(self.xcor() - self.step, self.ycor())

    def is_collide(self, sprite):
        dist = self.distance(sprite.xcor(), sprite.ycor())
        return dist < 30

    def set_move(self, x_start, y_start, x_end, y_end):
        self.x_start = x_start
        self.y_start = y_start
        self.x_end = x_end
        self.y_end = y_end
        self.goto(self.x_start, self.y_start)
        self.setheading(self.towards(self.x_end, self.y_end))
    
    def make_step(self):
        self.forward(self.step)
        if self.distance(self.x_end, self.y_end) < self.step:
            self.set_move(self.x_end, self.y_end, self.x_start, self.y_start)

player = Sprite(0, -100, 10)

obs1 = Sprite(-150, -10, 10, 'square', 'red')
obs1.set_move(-200, 0, 200, 0)

obs2 = Sprite(150, 50, 10, 'square', 'red')
obs2.set_move(200, 50, -200, 50)

obs3 = Sprite(-150, 120, 10, 'square', 'red')
obs3.set_move(-200, 120, 200, 120)

target = Sprite(0, 200, 10, 'triangle', 'green')

scr = player.getscreen()
scr.listen()

scr.onkey(player.move_up, 'Up')
scr.onkey(player.move_down, 'Down')
scr.onkey(player.move_left, 'Right')
scr.onkey(player.move_right, 'Left')

total_score = 0

while total_score < 3:
    obs1.make_step()
    obs2.make_step()
    obs3.make_step()
    if player.is_collide(obs1) or player.is_collide(obs2) or player.is_collide(obs3):
        target.hideturtle()
    if player.is_collide(target):
        total_score += 1
        player.goto(0, -100)

obs1.hideturtle()
obs2.hideturtle()
obs3.hideturtle()