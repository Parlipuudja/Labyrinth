import turtle
import time


print("define draw distance, prefer 36")
drawdist = int(input())
print("define grid size")
gridint = int(input())
decorbin = str(input("binary or decimal? B/D"))


turtle.speed(0)
turtle.mode("logo")
turtle.tracer(2, 100)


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



drawgrid()
#rowseed(1)
rowlist1 = makerowlist()
columnlist1 = makecolumnlist()
makeamaze(rowlist1, columnlist1)
turtle.exitonclick()
#turtle.setheading(0)
#drawup(drawdist)
#drawleft(drawdist * 3)