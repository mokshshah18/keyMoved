#imports
import pyautogui
import keyboard

# Global variables for tracking
virtualScreenX, virtualScreenY = 0, 0  # Track the top-left of current virtual screen

#functions to navigate
def enterMainScreen():
    print("Enter Main Screen")

def moveToGridBox(gridBoxChosen):
    global virtualScreenX, virtualScreenY, virtualScreenWidth, virtualScreenHeight, currentRecurseLevel, currentScreenBox
    
    # Calculate grid dimensions
    grid_width = virtualScreenWidth / 3
    grid_height = virtualScreenHeight / 3
    
    # Calculate box position (0-8)
    col = gridBoxChosen % 3
    row = gridBoxChosen // 3
    
    # Calculate center of the box within current virtual screen
    center_x = virtualScreenX + (col * grid_width) + (grid_width / 2)
    center_y = virtualScreenY + (row * grid_height) + (grid_height / 2)
    
    pyautogui.moveTo(center_x, center_y)
    currentScreenBox = gridBoxChosen  # Track which box we're in
    print(f"Moved to box {gridBoxChosen} at level {currentRecurseLevel}")

#screen parameters
screenWidth, screenHeight = pyautogui.size()
print(f"Total screen area: Width={screenWidth}, Height={screenHeight}")
virtualScreenWidth, virtualScreenHeight = screenWidth, screenHeight

#user mouse screen parameters
currentRecurseLevel = 1
currentScreenBox = 0

#hotkeys
keyboard.add_hotkey('shift+ctrl+1', enterMainScreen)

print("Press number keys 0-8 to navigate, 'enter' to recurse in, 'shift+tab' to go back, 'esc' to exit")

while True:
    if keyboard.is_pressed('esc'):
        print("Exiting...")
        break
    
    # Handle number keys
    for num in range(9):
        if keyboard.is_pressed(str(num)):
            moveToGridBox(num)
            # Wait for key release to avoid multiple triggers
            while keyboard.is_pressed(str(num)):
                pass
    
    # Recurse into current box (enter key)
    if keyboard.is_pressed('enter'):
        # Calculate which box we're currently in
        col = currentScreenBox % 3
        row = currentScreenBox // 3
        
        # Update virtual screen to be the selected box
        grid_width = virtualScreenWidth / 3
        grid_height = virtualScreenHeight / 3
        
        virtualScreenX += col * grid_width
        virtualScreenY += row * grid_height
        virtualScreenWidth = grid_width
        virtualScreenHeight = grid_height
        
        currentRecurseLevel += 1
        print(f"Recursed into box {currentScreenBox}. Now at level {currentRecurseLevel}")
        
        # Wait for key release
        while keyboard.is_pressed('enter'):
            pass
    
    # Go back a level
    if keyboard.is_pressed('shift+tab') and currentRecurseLevel > 1:
        # Calculate which box we came from in parent level
        parent_width = virtualScreenWidth * 3
        parent_height = virtualScreenHeight * 3
        
        # Figure out which parent box contains our current position
        col = int((virtualScreenX % parent_width) / virtualScreenWidth)
        row = int((virtualScreenY % parent_height) / virtualScreenHeight)
        parent_box = row * 3 + col
        
        # Restore parent virtual screen
        virtualScreenX = virtualScreenX - (col * virtualScreenWidth)
        virtualScreenY = virtualScreenY - (row * virtualScreenHeight)
        virtualScreenWidth = parent_width
        virtualScreenHeight = parent_height
        
        currentRecurseLevel -= 1
        currentScreenBox = parent_box
        print(f"Went back to level {currentRecurseLevel}, in box {parent_box}")
        
        # Wait for key release
        while keyboard.is_pressed('shift+tab'):
            pass