import turtle
import time


loaded = 0
turtle.speed(0)
turtle.mode("logo")
turtle.speed(0)
turtle.tracer(1, 10)

def loadsave(savememory):
    #savememory[drawdist, gridint, decorbin, rowlist, columnlist]
    global drawdist, gridint, decorbin, rowinput, columninput, loaded
    drawdist = savememory[0]
    gridint = savememory[1]
    decorbin = savememory[2]
    rowinput = savememory[3]
    columninput = savememory[4]
    loaded = 1

if input("load save? Y/N") == "N":
    print("define draw distance, prefer 36")
    drawdist = int(input())
    print("define grid size")
    gridint = int(input())
    decorbin = str(input("binary or decimal? B/D"))
else:
    print("save name?")
    savename = input()
    if savename == "save1":
        savmem = [36, 10, "D", "1023-816-28-968-384-154-527-0-102-480-1023", "639-46-28-92-440-28-142-867-224-482-1011"]
    loadsave(savmem)


def drawup(distance):
    turtle.setheading(0)
    turtle.forward(distance)

def drawright(distance):
    turtle.setheading(90)
    turtle.forward(distance)

def drawdown(distance):
    turtle.setheading(180)
    turtle.forward(distance)

def drawleft(distance):
    turtle.setheading(270)
    turtle.forward(distance)

def teleport(x, y):
    turtle.penup()
    turtle.setposition(x, y)
    turtle.pendown()

def oneup():
    turtle.setheading(0)
    turtle.forward(drawdist)

def oneright():
    turtle.setheading(90)
    turtle.forward(drawdist)

def onedown():
    turtle.setheading(180)
    turtle.forward(drawdist)

def oneleft():
    turtle.setheading(270)
    turtle.forward(drawdist)

def drawgrid():
    i = 0
    j = 0
    while i - 1 != gridint:
        x = (drawdist*(gridint))
        y = (drawdist*(gridint - i))
        teleport(x, y)
        drawright(drawdist*gridint)
        i += 1
    while j - 1 != gridint:
        x = (drawdist*(gridint + j))
        y = (drawdist*(gridint))
        teleport(x, y)
        drawdown(drawdist*gridint)
        j += 1
    i = 0
    j = 0

def requestseed():
    seed = int(input("input seed"))
    if decorbin != "B":
        seed = format(seed, 'b')
    return(seed)

def rowseed(rowfromup, number1):
    #number1 = requestseed()
    if decorbin != "B":
        number1 = format(number1, 'b')
    binary1 = str(number1).zfill(gridint)
    listbin1 = [int(i) for i in binary1]
    x = drawdist * gridint
    y = drawdist * (gridint - rowfromup)
    teleport(x, y)
    k = 0
    while True:
        #print('listbin1', listbin1)
        turtle.pendown()
        if len(listbin1) > 0:
            if listbin1[0] == 0: 
                turtle.color("white")
                drawright(drawdist)
            else:
                turtle.color("black")
                drawright(drawdist)
        else:
            turtle.color("black")
            break
        listbin1.pop(0)
        k += 1

def columnseed(columnfromleft, number1):
    #number1 = requestseed()
    if decorbin != "B":
        number1 = format(number1, 'b')
    binary1 = str(number1).zfill(gridint)
    listbin1 = [int(i) for i in binary1]
    x = drawdist * (gridint + columnfromleft)
    y = drawdist * gridint
    teleport(x, y)
    l = 0
    while True:
        #print('listbin1', listbin1)
        turtle.pendown()
        if len(listbin1) > 0:
            if listbin1[0] == 0: 
                turtle.color("white")
                drawdown(drawdist)
            else:
                turtle.color("black")
                drawdown(drawdist)
        else:
            turtle.color("black")
            break
        listbin1.pop(0)
        l += 1

def makerowlist():
    m = 0
    rowlist = []
    while m - 1 != gridint:
        if loaded == 1:
            global rowinput
            rowlist = rowinput.split("-")
            rowlist = list(map(int, rowlist))
            break
        if input("bypass?") == "1":
            print("Input all rows")
            rowinput = input()
            rowlist = rowinput.split("-")
            rowlist = list(map(int, rowlist))
            break
        print("Insert input of row", m)
        rowinput = int(input())
        rowlist.append(rowinput)
        m += 1
    return(rowlist)

def makecolumnlist():
    n = 0
    columnlist = []
    while n - 1 != gridint:
        if loaded == 1:
            global columninput
            columnlist = columninput.split("-")
            columnlist = list(map(int, columnlist))
            break
        if input("bypass?") == "1":
            print("Input all columns")     
            columninput = input()
            columnlist = columninput.split("-")
            columnlist = list(map(int, columnlist))
            break
        print("Insert input of column", n)
        columninput = int(input())
        columnlist.append(columninput)
        n += 1
    return(columnlist)

def movetoentrance(number1):
    if decorbin != "B":
        number1 = format(number1, 'b')
    binary1 = str(number1).zfill(gridint)
    listbin1 = [int(i) for i in binary1]
    x = drawdist * gridint
    y = drawdist * gridint
    teleport(x, y)
    while True:
        turtle.penup()
        if len(listbin1) > 0:
            if listbin1[0] == 0: 
                drawdown(drawdist)
                turtle.forward(drawdist * 0.5)
                turtle.pendown
            else:
                drawdown(drawdist)
        else:
            "no entrance available"
            break
        listbin1.pop(0)

def makeamaze(rowlist, columnlist):
    rowcount = 0
    while len(rowlist) != 0:
        zerorow = rowlist[0]
        rowseed(rowcount, zerorow)
        rowlist.pop(0)
        rowcount += 1
    columncount = 0
    while len(columnlist) != 0:
        zerocolumn = columnlist[0]
        columnseed(columncount, zerocolumn)
        columnlist.pop(0)
        columncount += 1
    print("Done!")

def jump():
    if turtle.isdown() is True:
        turtle.penup()
    else:
        turtle.pendown()

def endjoystick():
    turtle.onkeypress(None, "Up")
    turtle.onkeypress(None, "Right")
    turtle.onkeypress(None, "Down")
    turtle.onkeypress(None, "Left")
    turtle.onkeypress(None, "space")
    turtle.onkeypress(None, "m")
    turtle.listen()
    return

def joystick():
    turtle.pencolor("red")
    turtle.onkeypress(oneup, "Up")
    turtle.onkeypress(oneright, "Right")
    turtle.onkeypress(onedown, "Down")
    turtle.onkeypress(oneleft, "Left")
    turtle.onkeypress(jump, "space")
    turtle.onkeypress(endjoystick, "m")
    turtle.listen()
    return

def offset():
    turtle.penup()
    turtle.setheading(0)
    turtle.forward(drawdist * 0.5)
    turtle.setheading(90)
    turtle.forward(drawdist * 0.5)

drawgrid()
joystick()
rowlist1 = makerowlist()
columnlist1 = makecolumnlist()
#firstrow = rowlist1[0]
makeamaze(rowlist1, columnlist1)
#movetoentrance(firstrow)
offset()
joystick()
turtle.exitonclick()

