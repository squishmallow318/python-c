from cmu_graphics import *
import random
width = 1200
height = 618
app.height = height
app.width = width
app.background = 'lightCyan'

app.jump = False
app.lose = False
app.gravity = 3

app.count = 0
app.distance = 0

Evie = Group(Rect(451, 568, 50, 50, fill='lavender', border=None, borderWidth=2,
opacity=100, rotateAngle=0, dashes=False, align='left-top',
visible=True),Rect(460, 580, 30, 30, fill='pink', border=None, borderWidth=2,
opacity=100, rotateAngle=0, dashes=False, align='left-top',
visible=True),Line(480, 590, 480, 600, fill='aqua', lineWidth=2, dashes=False, opacity=100,
visible=True, arrowStart=False, arrowEnd=False),Line(469, 590, 469, 600, fill='aqua', lineWidth=2, dashes=False, opacity=100,
visible=True, arrowStart=False, arrowEnd=False),Circle(459, 599, 5, fill='lavenderBlush', border=None,
borderWidth=2, opacity=100, rotateAngle=0, dashes=False,
align='center', visible=True),Circle(490, 599, 5, fill='lavenderBlush', border=None,
borderWidth=2, opacity=100, rotateAngle=0, dashes=False,
align='center', visible=True)
)

evilSpikes = []
def makeSpike():
    evilSpike = RegularPolygon(1220, 600, 29, 3, fill='salmon', border=None,
    borderWidth=2, opacity=100, rotateAngle=0, dashes=False,
    align='center', visible=True)
    evilSpikes.append(evilSpike)


makeSpike()

Evie.dy = 0

Evie.bottom = 618
def onKeyHold(space):
    if not app.jump:
        Evie.dy = -30
        app.jump = True
        app.count = 0
        app.distance = random.randint(32, 71)

def onStep():
    app.count +=1
    if app.count >= app.distance:
        makeSpike()
        app.count = 0
        app.distance = random.randint(32, 71)
    for e in evilSpikes:
        e.centerX -=7
        if Evie.hitsShape(e):
            Label("YOU LOSE!!!", 600, 309, size=50, font='arial', bold=False,
            italic=False, fill='red', border=None, borderWidth=2, opacity=100,
            rotateAngle=0, align='center', visible=True)

    if app.jump:
        print(Evie.bottom)
        Evie.dy += app.gravity
        Evie.top+= Evie.dy
    if Evie.bottom>=618:
        Evie.bottom = 618
        app.jump = False


    app.stepsPerSecond = 30


cmu_graphics.run()