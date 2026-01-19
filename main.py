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
keys_to_block = ['1', '2', '3', '4', '5', '6', '7', '8', '9', 'enter', 'tab', 'r', 'l', 'm', 'h', 'up', 'down']

# Mouse button state
mouse_button_held = None

#hotkeys
keyboard.add_hotkey('shift+ctrl+1', enterMainScreen)

print("Press Ctrl+Shift to activate navigation, Spacebar to pause, 'esc' to exit")
print("When active: Press number keys 1-9 to navigate, 'enter' to recurse in, 'shift+tab' to go back")
print("Mouse controls: 'r' = RMB, 'l' = LMB, 'm' = MMB, 'h' = hold down key")
print("Scroll: 'up' = scroll up, 'down' = scroll down")

def activate_program():
    global program_active
    program_active = True
    print("Navigation ACTIVATED")
    # Block keys from going to other applications
    for key in keys_to_block:
        keyboard.block_key(key)

def deactivate_program():
    global program_active, mouse_button_held
    program_active = False
    print("Navigation DEACTIVATED")
    # Release any held mouse button before deactivating
    if mouse_button_held:
        release_mouse_button(mouse_button_held)
        mouse_button_held = None
    # Unblock keys so they can go to other applications
    for key in keys_to_block:
        keyboard.unblock_key(key)

def click_mouse_button(button):
    """Click a mouse button at current position"""
    if button == 'l':
        pyautogui.click(button='left')
        print("Left mouse button clicked")
    elif button == 'r':
        pyautogui.click(button='right')
        print("Right mouse button clicked")
    elif button == 'm':
        pyautogui.click(button='middle')
        print("Middle mouse button clicked")

def hold_mouse_button(button):
    """Hold down a mouse button"""
    global mouse_button_held
    if button == 'l':
        pyautogui.mouseDown(button='left')
        print("Left mouse button held down")
        mouse_button_held = 'left'
    elif button == 'r':
        pyautogui.mouseDown(button='right')
        print("Right mouse button held down")
        mouse_button_held = 'right'
    elif button == 'm':
        pyautogui.mouseDown(button='middle')
        print("Middle mouse button held down")
        mouse_button_held = 'middle'

def release_mouse_button(button):
    """Release a mouse button"""
    global mouse_button_held
    if button == 'left' or (button == 'l' and mouse_button_held == 'left'):
        pyautogui.mouseUp(button='left')
        print("Left mouse button released")
        mouse_button_held = None
    elif button == 'right' or (button == 'r' and mouse_button_held == 'right'):
        pyautogui.mouseUp(button='right')
        print("Right mouse button released")
        mouse_button_held = None
    elif button == 'middle' or (button == 'm' and mouse_button_held == 'middle'):
        pyautogui.mouseUp(button='middle')
        print("Middle mouse button released")
        mouse_button_held = None

def mouse_scroll(direction):
    """Scroll mouse wheel"""
    if direction == 'up':
        pyautogui.scroll(1)  # Scroll up
        print("Scrolled up")
    elif direction == 'down':
        pyautogui.scroll(-1)  # Scroll down
        print("Scrolled down")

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
    
    # Only process navigation and mouse keys if program is active
    if program_active:
        # Handle number keys 1-9
        for num in range(1, 10):
            if keyboard.is_pressed(str(num)):
                moveToGridBox(num)
                # Wait for key release to avoid multiple triggers
                while keyboard.is_pressed(str(num)):
                    pass
        
        # Mouse button controls
        if keyboard.is_pressed('l'):
            click_mouse_button('l')
            while keyboard.is_pressed('l'):
                pass
        
        if keyboard.is_pressed('r'):
            click_mouse_button('r')
            while keyboard.is_pressed('r'):
                pass
        
        if keyboard.is_pressed('m'):
            click_mouse_button('m')
            while keyboard.is_pressed('m'):
                pass
        
        # Hold down key (h) - when pressed, hold the last used mouse button
        if keyboard.is_pressed('h'):
            # Check which mouse button was last clicked to hold it
            # For simplicity, we'll hold left button when 'h' is pressed
            if not mouse_button_held:
                hold_mouse_button('l')
            while keyboard.is_pressed('h'):
                pass
        
        # Release any held mouse button when 'h' is released
        if mouse_button_held and not keyboard.is_pressed('h'):
            release_mouse_button(mouse_button_held)
        
        # Scroll controls
        if keyboard.is_pressed('up'):
            mouse_scroll('up')
            while keyboard.is_pressed('up'):
                pass
        
        if keyboard.is_pressed('down'):
            mouse_scroll('down')
            while keyboard.is_pressed('down'):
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