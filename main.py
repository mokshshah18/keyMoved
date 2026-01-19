#imports
import pyautogui
import keyboard

#functions to navigate
def enterMainScreen():
    print("Enter Main Screen")
def moveToGridBox(virtualScreenWidth, virtualScreenHeight, currentMouseX, currentMouseY, gridBoxChosen):
    #based off grid box chosen move mouse to the corner of that grid
    newMouseX = screenBoxCoordinates[gridBoxChosen][0]
    newMouseY = screenBoxCoordinates[gridBoxChosen][1]
    pyautogui.moveTo(newMouseX, newMouseY)
    


#number of screens calculations

#screen parameters
screenWidth, screenHeight = pyautogui.size()
print(f"Total screen area: Width={screenWidth}, Height={screenHeight}")
virtualScreenWidth, virtualScreenHeight = screenWidth, screenHeight
screenboxes = [0,1,2,3,4,5,6,7,8]

#grid box parameters    
screenBoxCoordinates = {
    0: (0,0),
    1: (screenWidth/3,0),
    2: (screenWidth/3*2,0),
    3: (0,screenHeight/3),
    4: (screenWidth/3,screenHeight/3),
    5: (screenWidth/3*2,screenHeight/3),
    6: (0,screenHeight/3*2),
    7: (screenWidth/3,screenHeight/3*2),
    8: (screenWidth/3*2,screenHeight/3*2)
}

#user mouse screen parameters for mouse calculations
currentRecurseLevel = 1
currentScreenBox = 0
currentMouseX, currentMouseY = pyautogui.position() 
nextMouseX, nextMouseY = 0,0

#hotkeys
keyboard.add_hotkey('shift+ctrl+1', enterMainScreen)

while True:
    if keyboard.is_pressed('esc'):
        break
    if keyboard.is_pressed('0'):
        gridBoxChosen = 0
        currentMouseX, currentMouseY = pyautogui.position()
        currentRecurseLevel = 1
        moveToGridBox(virtualScreenWidth, virtualScreenHeight, currentMouseX, currentMouseY, gridBoxChosen)
    if keyboard.is_pressed('shift+tab') and currentRecurseLevel > 1:
        currentRecurseLevel -= 1
        virtualScreenWidth, virtualScreenHeight = screenWidth*3, screenHeight*3
    if keyboard.is_pressed('enter'):
        currentRecurseLevel += 1
        virtualScreenWidth, virtualScreenHeight = screenWidth/3, screenHeight/3
    nextMouseX, nextMouseY = pyautogui.position()
