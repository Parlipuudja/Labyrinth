import turtle
import time

#
# Tiim 01101110 01101111 00100000 01100010 01101001 01110100 01100011 01101000 01100101 01110011 00111111
# Marie Aamisepp
# Hendrik Pärli
# Reti Reinik
# Sigrid Siinmaa
#


loaded = 0
turtle.mode("logo")
turtle.tracer(0, 0)

def loadsave(savememory):
    #savememory[drawdist, gridint, decorbin, rowlist, columnlist, startrow, startcolumn]
    global drawdist, gridint, decorbin, rowinput, columninput, loaded, startrow, startcolumn, startgamemsg, finishlocation, eventlocation1, gametitle, finishmessage, eventinput2, eventinput3, eventinput4, eventinput5, eventinput6, eventinput7, eventlocation2
    drawdist = savememory[0]
    gridint = savememory[1]
    decorbin = savememory[2]
    rowinput = savememory[3]
    columninput = savememory[4]
    startrow = savememory[5]
    startcolumn = savememory[6]
    startgamemsg = savememory[7]
    finishlocation = savememory[8]
    eventlocation1 = savememory[9]
    gametitle = savememory[10]
    finishmessage = savememory[11]
    eventinput2 = savememory[12]
    eventinput3 = savememory[13]
    eventinput4 = savememory[14]
    eventinput5 = savememory[15]
    eventinput6 = savememory[16]
    eventinput7 = savememory[17]
    eventlocation2 = savememory[18]
    loaded = 1

def startgameprompt():
    #print("load save? Y/N (Y)")
    #if input() == "N":
        #print("define draw distance, prefer 36")
        #drawdist = int(input())
        #print("define grid size")
        #gridint = int(input())
        #print("define start row")
        #startrow = int(input())
        #print("define start column")
        #startcolumn = int(input())
        #decorbin = str(input("binary or decimal? B/D"))
    #else:
    #print("save name? (save1)")
    savmem = None
    #savename = input()
    savename = "save1"
    if savename == "save3":
        savmem = [36, 10, "D", "1023-816-28-968-384-154-527-0-102-480-1023", "767-46-28-92-440-28-142-867-224-482-1011", 7, 10, "Oled eksinud ära Kopli tänavatele. Pead leidma Kopli tänavate rägastikust väljapääsu. (Liigu nooltega)", "(342.00,306.00)", "(450.00,198.00)", "Kopli","Oled pääsenud Koplist.", "Su ees on imelik Kopli mees. Kas jooksed ära (1) või kõnnid edasi (2) ?", "Tark tegu. Elad edasi, et eksleda Koplis.", "Sinu kõrval peatub valge kaubik...", ".",".",".", "."]
    if savename == "save2":
        savmem = [50, 10, "D", "1023-816-28-968-384-154-527-0-102-480-1023", "767-46-28-92-440-28-142-867-224-482-1011", 7, 10, "Oled eksinud ära Kopli tänavatele. Pead leidma Kopli tänavate rägastikust väljapääsu. (Liigu nooltega)", "(475.00,425.00)", "(625.00,275.00)", "Kopli","Oled pääsenud Koplist.", "Su ees on imelik Kopli mees. Kas jooksed ära (1) või kõnnid edasi (2) ?", "Tark tegu. Elad edasi, et eksleda Koplis.", "Sinu kõrval peatub valge kaubik...",".",".",".", "."]
    if savename == "save1":
        savmem = [36, 10, "D", "1023-946-412-1000-400-154-527-14-102-482-1023", "767-46-28-348-440-92-142-867-224-482-1015", 7, 10, "Oled eksinud ära Kopli tänavatele. Pead leidma Kopli tänavate rägastikust väljapääsu. (Liigu nooltega, vajuta OK ja pane mäng täisekraanile)", "(342.00,306.00)", "(450.00,198.00)", "Kopli","Oled pääsenud Koplist.", "Su ees on imelik Kopli mees. Kas jooksed ära (1) või kõnnid edasi (2) ?", "Tark tegu. Elad edasi, et eksleda Koplis.", "Sinu kõrval peatub valge kaubik...", "Leiad maast kahtlase pudeli. Kas viskad pudeli ära (1) või kustutad oma janu (2) ?", "Viskasid pudeli juuresolevasse prügikasti. Eksled Koplis edasi.", "Joogil oli halb maitse, minestasid Kopli tänaval ära.", "(486.00,306.00)"]
    if savmem != None:
        loadsave(savmem)
    else: startgameprompt()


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

def playerup():
    turtle.setheading(0)
    playerforward()

def playerright():
    turtle.setheading(90)
    playerforward()
    
def playerdown():
    turtle.setheading(180)
    playerforward()
    
def playerleft():
    turtle.setheading(270)
    playerforward()
    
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

def movetoentrance():
    x = ((gridint + startcolumn) * drawdist) + drawdist * 0.5
    y = ((gridint - startrow) * drawdist) + drawdist * 0.5
    teleport(x, y)

def makeamaze(rowlistx, columnlistx):
    rowcount = 0
    crntrowlist = []
    crntrowlist.extend(rowlistx)
    while len(crntrowlist) != 0:
        zerorow = crntrowlist[0]
        rowseed(rowcount, zerorow)
        crntrowlist.pop(0)
        rowcount += 1
    columncount = 0
    crntcolumnlist = []
    crntcolumnlist.extend(columnlistx)
    while len(crntcolumnlist) != 0:
        zerocolumn = crntcolumnlist[0]
        columnseed(columncount, zerocolumn)
        crntcolumnlist.pop(0)
        columncount += 1

def jump():
    if turtle.isdown() is True:
        turtle.penup()
    else:
        turtle.pendown()

def rewind():
    turtle.undo()

def ping():
    print("coord", turtle.position())

def endjoystick():
    turtle.tracer(0, 0)
    turtle.onkeypress(None, "Up")
    turtle.onkeypress(None, "Right")
    turtle.onkeypress(None, "Down")
    turtle.onkeypress(None, "Left")
    turtle.onkeypress(None, "space")
    turtle.onkeypress(None, "m")
    turtle.onkeypress(None, "r")
    turtle.listen()
    return

def joystick():
    turtle.tracer(1, 0)
    turtle.pencolor("red")
    turtle.onkeypress(playerup, "Up")
    turtle.onkeypress(playerright, "Right")
    turtle.onkeypress(playerdown, "Down")
    turtle.onkeypress(playerleft, "Left")
    #turtle.onkeypress(jump, "space")
    turtle.onkeypress(ping, "p")
    turtle.onkeypress(rewind, "r")
    turtle.onkeypress(endjoystick, "m")
    #turtle.onkeypress(checkforcollision, "any")
    turtle.listen()
    return

def offset():
    turtle.penup()
    turtle.setheading(0)
    turtle.forward(drawdist * 0.5)
    turtle.setheading(90)
    turtle.forward(drawdist * 0.5)

def event1():
    global eventlocation1, gametitle, eventinput2, eventinput3
    #print(eventlocation, (turtle.position()))
    if str(eventlocation1) == str(turtle.position()):
        endjoystick()
        eventresponse1 = turtle.textinput(gametitle, eventinput2) #sündmus
        if eventresponse1 == "1": #hea vastus
            turtle.textinput(gametitle, eventinput3)
            joystick()
        elif eventresponse1 == "2": #halb vastus
            turtle.textinput(gametitle, eventinput4)
            turtle.bye()
            exit
            
def event1():
    global eventlocation1, gametitle
    #print(eventlocation, (turtle.position()))
    if str(eventlocation1) == str(turtle.position()):
        endjoystick()
        eventresponse1 = turtle.textinput(gametitle, eventinput2) #sündmus
        if eventresponse1 == "1": #hea vastus
            turtle.textinput(gametitle, eventinput3)
            joystick()
        elif eventresponse1 == "2": #halb vastus
            turtle.textinput(gametitle, eventinput4)
            turtle.bye()
            exit

def event2():
    global eventlocation2, gametitle
    #print(eventlocation, (turtle.position()))
    if str(eventlocation2) == str(turtle.position()):
        endjoystick()
        eventresponse1 = turtle.textinput(gametitle, eventinput5) #sündmus
        if eventresponse1 == "1": #hea vastus
            turtle.textinput(gametitle, eventinput6)
            joystick()
        elif eventresponse1 == "2": #halb vastus
            turtle.textinput(gametitle, eventinput7)
            turtle.bye()
            exit

def mapoutrows(rowlistx):
    global rowmap
    rowcount = 0
    crntrowlist = []
    rowmap = []
    crntrowlist.extend(rowlistx)
    while len(crntrowlist) != 0:
        y = drawdist * (gridint - rowcount)
        zerorow = crntrowlist[0]
        zerolist = [*(str(zerorow))]
        wallcount = 0
        while len(zerolist) != 0:
            x = drawdist * (gridint + rowcount + drawdist * 0.5)
            if zerolist[0] == "1":
                stringxy = ','.join(map(str, [x, y]))
                rowmap.append(stringxy)
            zerolist.pop(0)
            wallcount += 1
        crntrowlist.pop(0)
        rowcount += 1
    #print("ROWMAP", rowmap)

def mapoutcolumns(columnlistx):
    global columnmap
    columncount = 0
    crntcolumnlist = []
    columnmap = []
    crntcolumnlist.extend(columnlistx)
    while len(crntcolumnlist) != 0:
        x = drawdist * (gridint + columncount)
        firstcolumn = crntcolumnlist[0]
        if decorbin != "B":
            firstcolumn = format((crntcolumnlist[0]), 'b')
        zerocolumn = str((firstcolumn)).zfill(gridint)
        zerocolumn = [int(i) for i in zerocolumn]
        zerolist = [*(str(zerocolumn))]
        zerolist.remove("[")
        zerolist.remove(",")
        zerolist.remove(" ")
        wallcount = 0
        #print("test", zerolist)
        while len(zerolist) != 0:
            y = ((drawdist - wallcount) * gridint) - (drawdist * 0.5)
            if zerolist[0] == "1":
                stringxy = ','.join(map(str, [x, y]))
                columnmap.append(stringxy)
            zerolist.pop(0)
            wallcount += 1
        crntcolumnlist.pop(0)
        columncount += 1
    #print("COLUMNMAP", columnmap, len(columnmap))

def playerforward():
    global rowmap, columnmap
    crntposition = turtle.position()
    turtle.forward(drawdist * 0.5)
    if rowmap.count(crntposition) == 1: 
        turtle.undo()
    elif columnmap.count(crntposition) == 1:
        turtle.undo()
    else: turtle.forward(drawdist * 0.5)
    event1()
    event2()
    checkforfinish()

#def playerforward(): useless, turtle cant read color
    #turtle.forward(drawdist * 0.5)
    #belowcolor = str(turtle.getscreen)
    #if belowcolor == "<function getscreen at 0x03819B28>":
        #turtle.undo()
    #else: turtle.forward(drawdist * 0.5)

def startgamemessage():
    global startgamemsg
    turtle.textinput(gametitle, startgamemsg)

def checkforfinish():
    #print("coord", turtle.position())
    if str(turtle.position()) == finishlocation:
            turtle.textinput(gametitle, finishmessage)
            turtle.bye()
            exit

def thewholegame():
    startgameprompt()
    drawgrid()
    rowlist1 = makerowlist()
    columnlist1 = makecolumnlist()
    makeamaze(rowlist1, columnlist1)
    movetoentrance()
    #offset()
    mapoutrows(rowlist1)
    mapoutcolumns(columnlist1)
    startgamemessage()
    joystick()
    turtle.exitonclick()

thewholegame()

#use turtle.getscreen() for collision detection