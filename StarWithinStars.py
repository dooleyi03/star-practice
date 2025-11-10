
import turtle as t
from Star import Star


def setTurtlePosition(x, y):
    t.penup()
    t.goto(x, y)
    t.pendown()


def maximizeWindow():
    screen = t.Screen()
    screen.setup(width=1.0, height=1.0)


def isEven(num):
    return num % 2 == 0


def drawStarsWithinStars(myStar, numStars):
    # Your code starts here
    for i in range(numStars):
        if isEven(i):
            myStar.setFillColor('white')
        else:
            myStar.setFillColor('yellow')
        myStar.moveTurtle()
        myStar.drawWithColor()
        myStar.setStarSize(myStar.starSize * .80)
        myStar.updateXCor(-myStar.starSize * .09)
        myStar.updateYCor(-myStar.starSize * .18)


def start():
    t.shape("turtle")
    t.shapesize(stretch_wid=1.0, stretch_len=1.0)
    maximizeWindow()
    t.speed('fastest')
    t.title('Isabel Dooley - Stars Within Stars')

    myScreen = t.Screen()
    maxScreenWidth = myScreen.window_width()
    maxScreenHeight = myScreen.window_height()
    screenMargin = 25

    setTurtlePosition(-maxScreenWidth / 2 + screenMargin, maxScreenHeight / 3)

    textTobeDisplayed = "Figure: Stars Within Stars"
    t.color('white')
    t.write(textTobeDisplayed, font=('Helvetica', 16))

    t.Screen().bgcolor('black')
    myStar = Star(yCor=maxScreenHeight / 4, starSize=200, fillColor='white', borderColor='black', borderThickness=1)
    numStars = 11
    myStar.setBorderColor('black')
    drawStarsWithinStars(myStar, numStars)


if __name__ == '__main__':
    start()
    t.hideturtle()
    t.done()

