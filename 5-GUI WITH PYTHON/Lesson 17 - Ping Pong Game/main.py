
from tkinter import *
import time
import random
from tkinter import messagebox

my_win = Tk()
my_win.title("Ping Pong")

# Cannot change the window size
my_win.resizable(0, 0)

# Canvas dimensions
canvas_width = 600
canvas_height = 500

# Creating a canvas widget
canvas = Canvas(
    my_win,
    width=canvas_width,
    height=canvas_height,
    bg="black"
)
canvas.pack()

# Make a font for showing the score
score_font = ("Arial", 20, "bold")

# Create score text
scoring_text = canvas.create_text(
    300, 20,
    font=score_font,
    text="0:0",
    fill="blue"
)

# Create a line in the centre
canvas.create_line(
    canvas_width/2, 0,
    canvas_width/2, canvas_height,
    fill="white"
)

# Draw a circle at the centre
x = canvas_width/2
y = canvas_height/2
r = 50

x0 = x - r
y0 = y - r
x1 = x + r
y1 = y + r

middle_circle = canvas.create_oval(
    x0, y0, x1, y1,
    outline="white"
)


# Paddle dimensions
paddle_width = 20
paddle_height = 80


# Creating a class for paddle
class Paddle:

    def __init__(self, canvas, color, x, y):

        self.canvas = canvas

        # Create paddle rectangle
        self.paddle = canvas.create_rectangle(
            x, y,
            x + paddle_width,
            y + paddle_height,
            fill=color
        )

        # Speed of paddle
        self.delta = 0

    # Function to move paddle using keyboard
    def moveUpDownUsing(self, keypressUp, keypressDown):

        # Binding for moving paddle up
        self.canvas.bind_all(
            keypressUp,
            self.moveUp
        )

        # Binding for moving paddle down
        self.canvas.bind_all(
            keypressDown,
            self.moveDown
        )

    # Main behaviour function to move paddle
    def draw(self):

        # Move the paddle vertically
        self.canvas.move(self.paddle, 0, self.delta)

        pos = self.canvas.coords(self.paddle)

        # If paddle touches the top
        if pos[1] <= 0:
            self.delta = 0

        # If paddle touches the bottom
        if pos[3] >= canvas_height:
            self.delta = 0

    # Move paddle upwards
    def moveUp(self, event):
        self.delta = -4

    # Move paddle downwards
    def moveDown(self, event):
        self.delta = 4


# Create paddles
leftPaddle = Paddle(
    canvas, "orange", 10, canvas_height/2
)

leftPaddle.moveUpDownUsing('w', 's')

rightPaddle = Paddle(
    canvas, "green", 570, canvas_height/2
)

rightPaddle.moveUpDownUsing(
    '<KeyPress-Up>',
    '<KeyPress-Down>'
)


# Scores
leftPaddleScore = 0
rightPaddleScore = 0


# Create the ball
class Ball:

    global leftPaddle, rightPaddle

    def __init__(self, canvas, color):

        self.canvas = canvas

        # Create the ball
        self.ball = canvas.create_oval(
            10, 10, 30, 30,
            fill=color
        )

        # Move ball to the centre
        self.canvas.move(
            self.ball,
            canvas_width/2,
            canvas_height/2
        )

        # Ball moves horizontally and vertically
        self.deltax = random.randint(-4, 4)
        self.deltay = random.randint(-4, 4)

    # Function which makes the ball move
    def draw(self):

        global leftPaddleScore, rightPaddleScore

        self.canvas.move(
            self.ball,
            self.deltax,
            self.deltay
        )

        # Get the position of the ball
        pos = self.canvas.coords(self.ball)

        # If ball hits the top edge
        if pos[1] <= 0:

            # Start sending it downwards
            self.deltay = random.randint(1, 4)

        # If ball hits the bottom edge
        if pos[3] >= canvas_height:

            # Start sending it upwards
            self.deltay = random.randint(-4, -1)

        # If ball hits the left side
        if pos[0] <= 0:

            # Start sending it to the right
            self.deltax = 4

            rightPaddleScore += 1

            canvas.itemconfigure(
                scoring_text,
                text=str(leftPaddleScore) + " : " + str(rightPaddleScore)
            )

        # If ball hits the right side
        if pos[2] >= canvas_width:

            # Send it to the left
            self.deltax = -4

            leftPaddleScore += 1

            canvas.itemconfigure(
                scoring_text,
                text=str(leftPaddleScore) + " : " + str(rightPaddleScore)
            )

        # Checking if ball hits the paddles
        if self.hit_paddle1(pos) == True:
            self.deltax = 4

        if self.hit_paddle2(pos) == True:
            self.deltax = -4

    # Check if ball touches the left paddle
    def hit_paddle1(self, pos):

        global leftPaddle

        paddle_pos = self.canvas.coords(leftPaddle.paddle)

        if pos[1] >= paddle_pos[1] and pos[1] <= paddle_pos[3]:

            if pos[0] >= paddle_pos[0] and pos[0] <= paddle_pos[2]:
                return True

        return False

    # Check if ball touches the right paddle
    def hit_paddle2(self, pos):

        global rightPaddle

        paddle_pos = self.canvas.coords(rightPaddle.paddle)

        if pos[1] >= paddle_pos[1] and pos[1] <= paddle_pos[3]:

            if pos[2] >= paddle_pos[0] and pos[2] <= paddle_pos[2]:
                return True

        return False


# Create the ball
ball = Ball(canvas, "yellow")


# Main game loop
while 1:

    leftPaddle.draw()
    rightPaddle.draw()
    ball.draw()

    my_win.update_idletasks()
    my_win.update()

    time.sleep(0.01)

    # Game stops when one player scores 10
    if leftPaddleScore == 10 or rightPaddleScore == 10:

        messagebox.showinfo(
            "Game Over",
            "Left Player = " + str(leftPaddleScore) +
            " Right Player = " + str(rightPaddleScore)
        )

        break


my_win.mainloop()
