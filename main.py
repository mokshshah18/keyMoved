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

    mapping = {
        1: (0, 2), 2: (1, 2), 3: (2, 2),
        4: (0, 1), 5: (1, 1), 6: (2, 1),
        7: (0, 0), 8: (1, 0), 9: (2, 0)
    }
    
    col, row = mapping[gridBoxChosen]
    
    # Calculate center of the box within current virtual screen
    center_x = virtualScreenX + (col * grid_width) + (grid_width / 2)
    center_y = virtualScreenY + (row * grid_height) + (grid_height / 2)
    
    pyautogui.moveTo(center_x, center_y)
    currentScreenBox = col + row * 3  # Track which box we're in (0-8 internally)
    print(f"Moved to box {gridBoxChosen} at level {currentRecurseLevel}")

#screen parameters
screenWidth, screenHeight = pyautogui.size()
print(f"Total screen area: Width={screenWidth}, Height={screenHeight}")
virtualScreenWidth, virtualScreenHeight = screenWidth, screenHeight

#user mouse screen parameters
currentRecurseLevel = 1
currentScreenBox = 4  # Start at center (box 5, which is position 4 internally)

# Program state
program_active = False  # Start in inactive state

# Keys to block when program is active
keys_to_block = ['1', '2', '3', '4', '5', '6', '7', '8', '9', 'enter', 'tab']

#hotkeys
keyboard.add_hotkey('shift+ctrl+1', enterMainScreen)

print("Press Ctrl+Shift to activate navigation, Spacebar to pause, 'esc' to exit")
print("When active: Press number keys 1-9 to navigate, 'enter' to recurse in, 'shift+tab' to go back")

def activate_program():
    global program_active
    program_active = True
    print("Navigation ACTIVATED")
    # Block keys from going to other applications
    for key in keys_to_block:
        keyboard.block_key(key)

def deactivate_program():
    global program_active
    program_active = False
    print("Navigation DEACTIVATED")
    # Unblock keys so they can go to other applications
    for key in keys_to_block:
        keyboard.unblock_key(key)

while True:
    # ESC always quits regardless of state
    if keyboard.is_pressed('esc'):
        print("Exiting...")
        deactivate_program()  # Unblock keys before exiting
        break
    
    # Ctrl+Shift toggles program active state
    if keyboard.is_pressed('ctrl+shift'):
        if program_active:
            deactivate_program()
        else:
            activate_program()
        # Wait for key release
        while keyboard.is_pressed('ctrl+shift'):
            pass
    
    # Spacebar deactivates program
    if keyboard.is_pressed('space'):
        if program_active:
            deactivate_program()
            print("Navigation PAUSED")
        # Wait for key release
        while keyboard.is_pressed('space'):
            pass
    
    # Only process navigation keys if program is active
    if program_active:
        # Handle number keys 1-9
        for num in range(1, 10):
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
            print(f"Recursed into box {currentScreenBox + 1}. Now at level {currentRecurseLevel}")
            
            # Wait for key release
            while keyboard.is_pressed('enter'):
                pass
        
        # Go back a level (Note: using 'tab' not 'shift+tab' in block list since we only want to block tab)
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
            print(f"Went back to level {currentRecurseLevel}, in box {parent_box + 1}")
            
            # Wait for key release
            while keyboard.is_pressed('shift+tab'):
                pass