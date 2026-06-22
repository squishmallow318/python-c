#hi my name is Addy
#what is your name?
#DUBE NAME DUBIE CHOCOLATE.
from cmu_graphics import *

app.width = 1200
app.height = 560

Rect(0, 0, 1200, 500, fill= 'chocolate')
Rect(450, 50, 300, 450, fill = 'paleGoldenrod')

def draw_DUBIECHOCOLATE():
    DUBECHOCOLATE = Circle(600, 280, 80, fill='sienna', border=None,
       borderWidth=2, opacity=100, rotateAngle=0, dashes=False,
       align='center', visible=True)
    leftEye = Rect(560, 280, 15, 15, fill='peru', border=None, borderWidth=2,
     opacity=100, rotateAngle=0, dashes=False, align='left-top',
     visible=True)
    rightEye = Rect(630, 280, 15, 15, fill='peru', border=None, borderWidth=2,
     opacity=100, rotateAngle=0, dashes=False, align='left-top',
     visible=True)
    mouth = Arc(600, 320, 80, 40, 90, 180, fill='moccasin',
    border=None, borderWidth=2, opacity=100, rotateAngle=0, dashes=False,
    visible=True)
    cheek1 = Circle(540, 310, 5, fill='salmon', border=None,
       borderWidth=2, opacity=100, rotateAngle=0, dashes=False,
       align='center', visible=True)
    cheek2 = Circle(660, 310, 5, fill='salmon', border=None,
       borderWidth=2, opacity=100, rotateAngle=0, dashes=False,
       align='center', visible=True)      
    return DUBECHOCOLATE                                 
    

DUBIE =draw_DUBIECHOCOLATE()

def make_button(X, Y, R, fill, lable, lable_colour = "black"):
    button =Circle(X, Y, R, fill=fill, border=None,
       borderWidth=2, opacity=100, rotateAngle=0, dashes=False,
       align='center', visible=True)
    Label(lable, X, Y, size=12, font='arial', bold=False,
      italic=False, fill=lable_colour, border=None, borderWidth=2, opacity=100,
      rotateAngle=0, align='center', visible=True)
    
    return button

bRed = make_button(500, 400, R = 28, fill= 'red', lable = 'RED')
bOrange = make_button(558, 400, R = 28, fill= 'orange', lable = 'ORANGE')
bYellow = make_button(616, 400, R = 28, fill= 'yellow', lable = 'YELLOW')
bGreen = make_button(678, 400, R = 28, fill= 'lime', lable = 'GREEN')
bBlue = make_button(500, 460, R = 28, fill= 'cyan', lable = 'BLUE')
bPurple = make_button(558, 460, R = 28, fill= 'fuchsia', lable = 'PURPLE')
bPink = make_button(616, 460, R = 28, fill= 'lightPink', lable = 'PINK')
bWhite = make_button(678, 460, R = 28, fill= 'white', lable = 'WHITE')

def onMousePress(mx, my):
    if bRed.contains(mx, my):
        DUBIE.fill = 'red'
    if bOrange.contains(mx, my):
        DUBIE.fill = 'orange'
    if bYellow.contains(mx, my):
        DUBIE.fill = 'yellow'
    if bGreen.contains(mx, my):
        DUBIE.fill = 'lime'
    if bBlue.contains(mx, my):
        DUBIE.fill = 'cyan'
    if bPurple.contains(mx, my):
        DUBIE.fill = 'fuchsia'
    if bPink.contains(mx, my):
        DUBIE.fill = 'lightPink'
    if bWhite.contains(mx, my):
        DUBIE.fill = 'white'


cmu_graphics.run()
