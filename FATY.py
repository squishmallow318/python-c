from  cmu_graphics import *
app.size = 600
app.height = app.size
app.width = app.size
app.num_lines = 12
app.grid_width = app.size//app.num_lines
app.player_start = (0, 0)
app.lost = False
app.won = False
app.goal = (11, 11)

#making the vertical lines for the grid
for x in range (0, app.size, app.grid_width):
    Line(x, 0, x, app.height, fill='teal', lineWidth=2, dashes=False, opacity=100,
     visible=True, arrowStart=False, arrowEnd=False)

#making the horizontal lines for the grid
for y in range(0, app.size, app.grid_width):
    Line(0, y, app.width, y, fill='teal', lineWidth=2, dashes=False, opacity=100,
     visible=True, arrowStart=False, arrowEnd=False)

#make obstacles for the maze
#takes x and y arguments that correspond to location on the drawn grid, NOT cmu_graphics coordinates
#x and y start at 0 and go to num_lines-1
def makeObstacle(loc):
    xCor = loc[0]*app.grid_width
    yCor = loc[1]*app.grid_width
    obstacle = Rect(xCor, yCor, app.grid_width, app.grid_width, fill='black', border=None, borderWidth=2,
     opacity=100, rotateAngle=0, dashes=False, align='left-top',
     visible=True)
    return obstacle

#decide where to put obstacles
obstacle_locations = [(3, 4), (5, 2), (6, 2), (7, 2), (8, 2), (8, 1), (9, 1), (10, 1), (11, 1), (1, 2), 
                      (1, 3), (1, 4), (1, 5), (1, 6), (3, 3), (3, 2), (3, 1), (5, 0), (5, 4), (6, 4), (7, 4), 
                      (8, 4), (8, 5), (9, 5), (10, 5), (10, 4), (3, 6), (4, 6), (5, 6), (6, 6), (3, 7), (6, 7), 
                      (3, 8), (6, 8), (4, 8), (5, 8), (1, 10), (2, 10), (3, 10), (5, 10), 
                      (6, 10), (7, 10), (8, 10), (9, 10), (8, 7), (8, 8), (9, 8), (10, 8), 
                      (11, 8), (11, 9), (11, 10), (1, 1),(3,5),(2,5),(7,6)]
obstacles = []
#place obstacles
for coors in obstacle_locations:
    obstacles.append(makeObstacle(coors))

player = Rect(app.grid_width*app.player_start[0]+10, app.grid_width*app.player_start[1]+10, app.grid_width-20, app.grid_width-20, fill='blue', border=None, borderWidth=2,
     opacity=100, rotateAngle=0, dashes=False, align='left-top',
     visible=True)

goal = Rect(app.grid_width*app.goal[0]+10, app.grid_width*app.goal[1]+10, app.grid_width-20, app.grid_width-20, fill='green', border=None, borderWidth=2,
     opacity=100, rotateAngle=0, dashes=False, align='left-top',
     visible=True)

#These are the movement directions followed by the player 
directions = ["down", "down", "down", "down", "down", "down", "down", "down", "down", "down", "down", "right", "right", "right", "right", "right", "right", "right", "right", "right", "right", "right"]
              

#this is the function that determines the player's location after movement
def movePlayer(start, direction):
    if direction == "up":
        target = (start[0], start[1]-app.grid_width)
    elif direction == "down":
        target = (start[0], start[1]+app.grid_width)
    elif direction == "right":
        target = (start[0]+app.grid_width, start[1])
    elif direction == "left":
        target = (start[0]-app.grid_width, start[1])
    return target

loseMessage = Label("You Lose!", app.size//2, app.size//2, size=35, fill='red', border = None, borderWidth = 1, bold = True, visible= False)
winMessage = Label("You Win!", app.size//2, app.size//2, size=35, fill='green', border = None, borderWidth = 1, bold = True, visible= False)

app.moveNumber = 0
def onStep():
    if not app.lost and not app.won:
        target = movePlayer((player.left, player.top), directions[app.moveNumber])
        player.left = target[0]
        player.top = target[1]
    for x in range(len(obstacles)):
        if player.hitsShape(obstacles[x]):
            loseMessage.visible = True
            app.lost = True
            return
    if player.left == app.grid_width*app.goal[0]+10 and player.top == app.grid_width*app.goal[1]+10:
     app.won = True
     winMessage.visible = True
     player.toFront()
    app.moveNumber += 1

app.stepsPerSecond = 8

cmu_graphics.run()