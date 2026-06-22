#HI MY NM IS ADDY. SEE YOU TMU.
from cmu_graphics import *

MEZE = [
    [2,0,0,0,0,0,0,0,1,0,0,1,1,1,1],
    [0,0,0,0,0,0,0,1,1,0,0,1,1,1,1],
    [1,1,0,1,0,0,1,1,1,0,0,0,0,1,1],
    [0,0,0,1,1,0,0,1,0,0,1,1,0,1,1],
    [1,1,1,0,1,0,1,0,0,0,1,1,0,1,1],
    [0,0,1,0,1,0,0,0,1,1,0,0,0,0,0],
    [0,0,0,0,1,0,1,0,1,1,1,0,1,0,0],
    [0,0,0,1,1,0,0,1,0,1,0,0,1,0,1],
    [0,1,1,1,0,1,0,0,0,1,0,0,1,0,0],
    [0,1,0,1,1,1,1,1,0,1,0,0,1,0,0],
    [0,1,1,0,1,1,1,1,1,0,0,0,1,0,0],
    [0,1,1,0,0,0,0,1,0,0,0,0,1,1,0],
    [1,1,1,0,0,0,0,1,1,0,0,0,1,0,0],
    [0,0,1,0,1,1,1,1,1,1,1,1,1,0,1],
    [3,0,0,0,0,0,0,0,0,0,0,0,0,0,1]
]


SEZE = 39

RESE=len(MEZE[0])
CELE=len(MEZE[0])


app.width = SEZE * CELE
app.height = RESE * SEZE

for row in range(RESE):
    for col in range(CELE):
        if MEZE[row][col] == 1:
         Rect(col*SEZE, row*SEZE,SEZE,SEZE,fill='aqua', border=None, borderWidth=2,
     opacity=100, rotateAngle=0, dashes=False, align='left-top',
     visible=True)
        if MEZE[row][col] == 0:
          Rect(col*SEZE, row*SEZE,SEZE,SEZE,fill='violet', border=None, borderWidth=2,
     opacity=100, rotateAngle=0, dashes=False, align='left-top',
     visible=True) 

Boba = Image('boba tea.png', 3, 3, align = 'center')

Boba.centerX = 0.5 * SEZE
Boba.centerY = 0.5 * SEZE

KeyDown = set()

def onKeyPress(key):
   KeyDown.add(key)

def onKeyRelease(key):
   KeyDown.discard(key)

def onStep():
    changeX = 0
    changeY = 0
    
    if 'up' in KeyDown:
        changeY -= 5
    if 'down' in KeyDown:
        changeY += 5
    if 'left' in KeyDown:
        changeX -= 5
    if 'right' in KeyDown:
        changeX += 5

    newx = Boba.centerX + changeX
    newy = Boba.centerY + changeY

    left  = newx - 12
    right = newx + 12
    up  = newy - 12
    down = newy + 12

    if not(
       isWall(left, up)
       or isWall (right, up)
       or isWall (right, down)
       or isWall (left, down)
    ):

        Boba.centerX += changeX
        Boba.centerY += changeY

        if isWin(Boba.centerX, Boba.centerY):
           winBackround.visible = True
           winMeasage.visible = True


def isWall(x, y):
    mazeX = int(x // SEZE)
    mazeY = int(y // SEZE)

    if mazeX < 0 or mazeX >= CELE or mazeY <0 or mazeY >= RESE:
       return True
    
    # OK
    return MEZE[mazeY][mazeX] ==1#yay!no yes
def isWin(x, y):
    mazeX = int(x // SEZE)
    mazeY = int(y // SEZE)

    if mazeX < 0 or mazeX >= CELE or mazeY <0 or mazeY >= RESE:
       return False
    
    # OK
    return MEZE[mazeY][mazeX] ==3#

winBackround = Rect(0, 0, app.width, app.height, fill='lemonChiffon', border=None, borderWidth=2,
     opacity=100, rotateAngle=0, dashes=False, align='left-top',
     visible=False)

winMeasage = Label("YOU WIN!!! TRY VERSING A FRIEND.", app.width / 2, app.height / 2, size=30, font='arial', bold=False,
      italic=False, fill='lightCyan', border=None, borderWidth=2, opacity=100,
      rotateAngle=0, align='center', visible=False)


cmu_graphics.run()

