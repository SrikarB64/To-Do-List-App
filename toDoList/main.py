import tkinter as tk
from datetime import date, datetime
import csv
import os
today = date.today()
window = tk.Tk()
window.title("To Do List")
window.geometry("450x600")
window.resizable(True, True)
window.minsize(450,600)

objectCount = 0
printedObjects = []
buttonObjects = []
dateObjects = []
objectText = []
dateText = []
impList = []

def convertDate(dateString):
    dateList = dateString.split('/')
    date = datetime(int(dateList[2]), int(dateList[0]), int(dateList[1]))
    return date

def dateDueSort():
    dateSort(0, len(dateText))
    createListObjects()

def dateSort(startPos, endPos):
    tempDateList = []
    for i in range(startPos, endPos):
        tempDateList.append(convertDate(dateText[i]))
    for i in range(startPos, endPos):
        largerPos = i
        for j in range(i, len(tempDateList)):
            if tempDateList[largerPos] > tempDateList[j]:
                largerPos = j
        if largerPos != i:
            tempDateList[i],tempDateList[largerPos] = tempDateList[largerPos], tempDateList[i]
            objectText[i], objectText[largerPos] = objectText[largerPos], objectText[i]
            dateText[i], dateText[largerPos] = dateText[largerPos], dateText[i]
            impList[i], impList[largerPos] = impList[largerPos], impList[i]

def impSort():
    smallAmount = 0
    medAmount = 0
    largeAmount = 0
    for i in range(0, len(impList)):
            if impList[i] == 2:
                largeAmount += 1
            elif impList[i] == 1:
                medAmount+= 1
            elif impList[i] == 0:
                smallAmount += 1
    
    for i in range(0, len(impList)):
        largerPos = i
        for j in range(i, len(impList)):
            if impList[largerPos] < impList[j]:
                largerPos = j
        objectText[i], objectText[largerPos] = objectText[largerPos], objectText[i]
        dateText[i], dateText[largerPos] = dateText[largerPos], dateText[i]
        impList[i], impList[largerPos] = impList[largerPos], impList[i]
    
    dateSort(0,largeAmount)
    dateSort(largeAmount, largeAmount + medAmount)
    dateSort(largeAmount + medAmount, largeAmount + medAmount + smallAmount)
    
    createListObjects()

def addToList(inputBox, newEventWindow, monthSelector, daySelector, yearSelector, x):
    global objectCount
    objectCount += 1
    dateString = monthSelector.get() + "/" + daySelector.get() + "/" + yearSelector.get()
    objectText.append(inputBox.get())
    dateText.append(dateString)
    impList.append(x.get())
    createListObjects()
    newEventWindow.destroy()
    displayCount.config(text= "# of Objects: " + str(objectCount))

def addNewEvent():
    global objectCount
    newEventWindow = tk.Toplevel()
    newEventWindow.geometry("500x120")
    newEventWindow.resizable(False, False)
    inputLabel = tk.Label(newEventWindow, text= "New Entry: ").grid(row= 0, column= 0, sticky= "e")
    inputBox = tk.Entry(newEventWindow, width= 36)
    inputBox.grid(row= 0, column= 1, columnspan= 3)
    dateLabel = tk.Label(newEventWindow, text= "Completion Date (M/D/Y):").grid(row=1, column=0)
    monthVar = tk.DoubleVar(value=today.month)
    monthSelector = tk.Spinbox(newEventWindow, from_= 1, to= 12, width= 5, textvariable= monthVar, wrap= True)
    monthSelector.grid(row= 1, column= 1)
    dayVar = tk.DoubleVar(value= today.day)
    daySelector = tk.Spinbox(newEventWindow, from_= 1, to= 31, width= 5, textvariable= dayVar, wrap= True)
    daySelector.grid(row= 1, column= 2)
    yearVar = tk.DoubleVar(value=today.year)
    yearSelector = tk.Spinbox(newEventWindow, from_= 2020, to= 3000, width= 5, textvariable= yearVar, wrap= True)
    yearSelector.grid(row= 1, column= 3)
    x = tk.IntVar()
    x.set(0)
    impLabel = tk.Label(newEventWindow, text= "Importance Level:").grid(row=2, column=0)
    smallRadio = tk.Radiobutton(newEventWindow, text= "Small", variable= x, value= 0, fg= "green")
    smallRadio.grid(row= 2, column= 1)
    mediumRadio = tk.Radiobutton(newEventWindow, text= "Medium", variable= x, value= 1, fg= "orange")
    mediumRadio.grid(row= 2, column= 2)
    largeRadio = tk.Radiobutton(newEventWindow, text= "Large", variable= x, value= 2, fg= "red")
    largeRadio.grid(row= 2, column= 3)
    confirmButton = tk.Button(newEventWindow, text= "Add To List", command= lambda: addToList(inputBox, newEventWindow, monthSelector, daySelector, yearSelector, x))
    confirmButton.grid(row= 3, column= 0, columnspan= 4)
    
    createListObjects()

def changeVals(inputBox, changeEventWindow, monthSelector, daySelector, yearSelector, x, posx):
    dateString = monthSelector.get() + "/" + daySelector.get() + "/" + yearSelector.get()
    objectText[posx] = inputBox.get()
    dateText[posx] = dateString
    impList[posx] = x.get()
    createListObjects()
    changeEventWindow.destroy()

def changeEvent(pos):
    global objectCount
    changeEventWindow = tk.Toplevel()
    changeEventWindow.geometry("500x120")
    changeEventWindow.resizable(False, False)
    inputLabel = tk.Label(changeEventWindow, text= "Change Entry: ").grid(row= 0, column= 0, sticky= "e")
    entryText = tk.StringVar()
    entryText.set(objectText[pos])
    inputBox = tk.Entry(changeEventWindow, width= 36, text= entryText)
    inputBox.grid(row= 0, column= 1, columnspan= 3)
    
    dateList = dateText[pos].split('/')
    dateLabel = tk.Label(changeEventWindow, text= "Completion Date (M/D/Y):").grid(row=1, column=0)
    monthVar = tk.DoubleVar(value=dateList[0])
    monthSelector = tk.Spinbox(changeEventWindow, from_= 1, to= 12, width= 5, textvariable= monthVar, wrap= True)
    monthSelector.grid(row= 1, column= 1)
    dayVar = tk.DoubleVar(value= dateList[1])
    daySelector = tk.Spinbox(changeEventWindow, from_= 1, to= 31, width= 5, textvariable= dayVar, wrap= True)
    daySelector.grid(row= 1, column= 2)
    yearVar = tk.DoubleVar(value= dateList[2])
    yearSelector = tk.Spinbox(changeEventWindow, from_= 2020, to= 3000, width= 5, textvariable= yearVar, wrap= True)
    yearSelector.grid(row= 1, column= 3)
    
    x = tk.IntVar()
    x.set(impList[pos])
    impLabel = tk.Label(changeEventWindow, text= "Importance Level:").grid(row=2, column=0)
    smallRadio = tk.Radiobutton(changeEventWindow, text= "Small", variable= x, value= 0, fg= "green")
    smallRadio.grid(row= 2, column= 1)
    mediumRadio = tk.Radiobutton(changeEventWindow, text= "Medium", variable= x, value= 1, fg= "orange")
    mediumRadio.grid(row= 2, column= 2)
    largeRadio = tk.Radiobutton(changeEventWindow, text= "Large", variable= x, value= 2, fg= "red")
    largeRadio.grid(row= 2, column= 3)
    
    confirmButton = tk.Button(changeEventWindow, text= "Change List Item", command= lambda: changeVals(inputBox, changeEventWindow, monthSelector, daySelector, yearSelector, x, pos))
    confirmButton.grid(row= 3, column= 0, columnspan= 4)
    
    createListObjects()

def createListObjects():
    global objectCount
    for i in printedObjects:
        i.destroy()
    for i in buttonObjects:
        i.destroy()
    for i in dateObjects:
        i.destroy()
    printedObjects.clear()
    buttonObjects.clear()
    dateObjects.clear()
    for i in range(1, objectCount + 1, 1):
        buttonObjects.append(tk.Button(window, text= str(i), command= lambda pos = i-1: removeObject(pos)))
        buttonObjects[i-1].grid(row= i + 1, column= 0)
        dateObjects.append(tk.Button(window, text= dateText[i - 1], command= lambda pos = i-1: changeEvent(pos)))
        dateObjects[i-1].grid(row= i + 1, column= 1)
        if impList[i-1] == 0:
            dateObjects[i-1].config(fg= "green")
        elif impList[i-1] == 1:
            dateObjects[i-1].config(fg= "orange")
        elif impList[i-1] == 2:
            dateObjects[i-1].config(fg= "red")
        printedObjects.append(tk.Label(window, text= objectText[i - 1]))
        printedObjects[i-1].grid(row= i + 1, column= 2, sticky= "w")
    fileWrite()

def removeObject(pos):
    global objectCount
    if len(objectText) > 0 and 0 <= pos < len(objectText):
        objectText.pop(pos)
        dateText.pop(pos)
        impList.pop(pos)
        objectCount = len(objectText)
        displayCount.config(text="# of Objects: " + str(objectCount))
        createListObjects()

def fileWrite():
    with open(file= "/Users/srinivas/Desktop/code_folders_2/python/toDoList/output.csv", mode= "w") as file:
        for i in range(0, len(objectText)):
            file.write(dateText[i] + "," + str(impList[i]) + "," + objectText[i] + "\n")


def fileRead():
    global objectCount
    try:
        with open(file= "/Users/srinivas/Desktop/code_folders_2/python/toDoList/output.csv", mode= "r") as file:
            if os.path.getsize("/Users/srinivas/Desktop/code_folders_2/python/toDoList/output.csv") == 0:
                return
            content = csv.reader(file)
            for line in content:
                if len(line) != 0:
                    objectCount += 1
                    dateText.append(line[0])
                    impList.append(int(line[1]))
                    objectText.append(line[2])
    except FileNotFoundError:
        print("File not found or file doesn't exist, creating blank toDoList")

fileRead()

blankBuffer = tk.Label(window, text= "\n").grid(row= 0, column= 0)
blankBuffer2 = tk.Label(window, text= "\n", height= 1).grid(row = 1, column= 0)
createButton = tk.Button(window, text= "Create New List Item", command=addNewEvent)
createButton.place(relx= 0, rely= 0, anchor= "nw")
displayCount = tk.Label(window, text="# of Objects: " + str(objectCount))
displayCount.place(relx= 0.47, rely= 0.005, anchor= "n")
rankByDateButton = tk.Button(window, text= "Rank By Date Due", command= dateDueSort)
rankByDateButton.place(relx = 0, rely= 0.045, anchor= "nw")
rankByImpButton = tk.Button(window, text= "Rank By Importance", command= impSort)
rankByImpButton.place(relx= 0.32, rely= 0.045, anchor= "nw")


createListObjects()

window.mainloop()