#imports
import pyautogui
import keyboard
import tkinter as tk
import time

# Global variables for tracking
virtualScreenX, virtualScreenY = 0, 0  # Track the top-left of current virtual screen

# Tkinter overlay
overlay_window = None
overlay_canvas = None

def create_overlay():
    """Create a transparent overlay window"""
    global overlay_window, overlay_canvas
    
    overlay_window = tk.Tk()
    overlay_window.attributes('-fullscreen', True)
    overlay_window.attributes('-topmost', True)
    overlay_window.attributes('-transparentcolor', 'white')
    overlay_window.config(bg='white')
    
    # Make window click-through
    overlay_window.wm_attributes('-alpha', 0.3)  # 30% opacity
    overlay_window.overrideredirect(True)
    
    overlay_canvas = tk.Canvas(overlay_window, bg='white', highlightthickness=0)
    overlay_canvas.pack(fill=tk.BOTH, expand=True)
    
    return overlay_window

def update_overlay():
    """Update the grid overlay based on current virtual screen"""
    global overlay_canvas, virtualScreenX, virtualScreenY, virtualScreenWidth, virtualScreenHeight
    
    if not overlay_canvas:
        return
    
    # Clear previous drawings
    overlay_canvas.delete("all")
    
    # Draw 3x3 grid
    grid_width = virtualScreenWidth / 3
    grid_height = virtualScreenHeight / 3
    
    # Draw vertical lines
    for i in range(1, 3):
        x = virtualScreenX + i * grid_width
        overlay_canvas.create_line(x, virtualScreenY, x, virtualScreenY + virtualScreenHeight, 
                                  fill='red', width=2)
    
    # Draw horizontal lines
    for i in range(1, 3):
        y = virtualScreenY + i * grid_height
        overlay_canvas.create_line(virtualScreenX, y, virtualScreenX + virtualScreenWidth, y, 
                                  fill='red', width=2)
    
    # Draw box numbers (numpad layout)
    mapping = {
        1: (0, 2), 2: (1, 2), 3: (2, 2),
        4: (0, 1), 5: (1, 1), 6: (2, 1),
        7: (0, 0), 8: (1, 0), 9: (2, 0)
    }
    
    for num, (col, row) in mapping.items():
        center_x = virtualScreenX + (col * grid_width) + (grid_width / 2)
        center_y = virtualScreenY + (row * grid_height) + (grid_height / 2)
        
        # Draw number with background for visibility
        overlay_canvas.create_rectangle(center_x - 15, center_y - 15, center_x + 15, center_y + 15, 
                                       fill='black', outline='')
        overlay_canvas.create_text(center_x, center_y, text=str(num), 
                                  fill='white', font=('Arial', 14, 'bold'))
    
    # Draw current level indicator
    overlay_canvas.create_text(10, 10, text=f"Level: {currentRecurseLevel}", 
                              anchor='nw', fill='blue', font=('Arial', 12, 'bold'))
    
    overlay_canvas.update()

def start_overlay():
    """Start the overlay window"""
    global overlay_window
    try:
        overlay_window = create_overlay()
        update_overlay()
        # Process Tkinter events without blocking
        overlay_window.update_idletasks()
        overlay_window.update()
        return True
    except Exception as e:
        print(f"Could not start overlay: {e}")
        return False

def close_overlay():
    """Close the overlay window"""
    global overlay_window
    if overlay_window:
        overlay_window.destroy()
        overlay_window = None

#functions to navigate
def enterMainScreen():
    print("Enter Main Screen")

def moveAndRecurseToGridBox(gridBoxChosen):
    """Move to and automatically recurse into the selected box"""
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
    
    # Move mouse
    pyautogui.moveTo(center_x, center_y)
    
    # Update current screen box
    currentScreenBox = col + row * 3
    
    # AUTOMATICALLY RECURSE into the selected box
    # Update virtual screen to be the selected box
    virtualScreenX += col * grid_width
    virtualScreenY += row * grid_height
    virtualScreenWidth = grid_width
    virtualScreenHeight = grid_height
    
    currentRecurseLevel += 1
    print(f"Moved to and recursed into box {gridBoxChosen} at level {currentRecurseLevel}")
    
    # Update overlay
    update_overlay()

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
keys_to_block = ['1', '2', '3', '4', '5', '6', '7', '8', '9', 'enter', 'tab', 'z', 'x', 'c', 's', 'up', 'down']

# Mouse button state
mouse_button_held = None

#hotkeys
keyboard.add_hotkey('shift+ctrl+1', enterMainScreen)

print("Press Ctrl+Shift to activate navigation, Spacebar to pause, 'esc+q' to exit")
print("When active: Press number keys 1-9 to move AND recurse, 'shift+tab' to go back")
print("Mouse controls: 'z' = LMB, 'c' = RMB, 'x' = MMB, 's' = hold down key (s for 'sticky')")
print("Scroll: 'up' = scroll up, 'down' = scroll down")

def activate_program():
    global program_active
    program_active = True
    
    # Start overlay
    if not overlay_window:
        if start_overlay():
            print("Overlay started")
        else:
            print("Could not start overlay - continuing without it")
    elif overlay_window:
        # Show existing overlay
        overlay_window.deiconify()
    
    print("Navigation ACTIVATED")
    # Block keys from going to other applications
    for key in keys_to_block:
        keyboard.block_key(key)
    
    # Update overlay
    update_overlay()

def deactivate_program():
    global program_active, mouse_button_held
    program_active = False
    print("Navigation DEACTIVATED")
    
    # Release any held mouse button before deactivating
    if mouse_button_held:
        release_mouse_button(mouse_button_held)
        mouse_button_held = None
    
    # Hide overlay but don't close it
    if overlay_window:
        overlay_window.withdraw()
        print("Overlay hidden")
    
    # Unblock keys so they can go to other applications
    for key in keys_to_block:
        keyboard.unblock_key(key)

def click_mouse_button(button):
    """Click a mouse button at current position - FIXED to work at any recursion level"""
    # Get the absolute screen position of current mouse location
    # pyautogui.position() returns absolute screen coordinates
    current_x, current_y = pyautogui.position()
    
    if button == 'z':  # LMB
        pyautogui.click(x=current_x, y=current_y, button='left')
        print("Left mouse button clicked")
    elif button == 'c':  # RMB
        pyautogui.click(x=current_x, y=current_y, button='right')
        print("Right mouse button clicked")
    elif button == 'x':  # MMB
        pyautogui.click(x=current_x, y=current_y, button='middle')
        print("Middle mouse button clicked")

def hold_mouse_button(button):
    """Hold down a mouse button"""
    global mouse_button_held
    # Get absolute screen position
    current_x, current_y = pyautogui.position()
    
    if button == 'z':  # LMB
        pyautogui.mouseDown(x=current_x, y=current_y, button='left')
        print("Left mouse button held down")
        mouse_button_held = 'left'
    elif button == 'c':  # RMB
        pyautogui.mouseDown(x=current_x, y=current_y, button='right')
        print("Right mouse button held down")
        mouse_button_held = 'right'
    elif button == 'x':  # MMB
        pyautogui.mouseDown(x=current_x, y=current_y, button='middle')
        print("Middle mouse button held down")
        mouse_button_held = 'middle'

def release_mouse_button(button):
    """Release a mouse button"""
    global mouse_button_held
    if button == 'left' or (button == 'z' and mouse_button_held == 'left'):
        pyautogui.mouseUp(button='left')
        print("Left mouse button released")
        mouse_button_held = None
    elif button == 'right' or (button == 'c' and mouse_button_held == 'right'):
        pyautogui.mouseUp(button='right')
        print("Right mouse button released")
        mouse_button_held = None
    elif button == 'middle' or (button == 'x' and mouse_button_held == 'middle'):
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

# Main loop
try:
    while True:
        # ESC + Q to quit (must press both at same time)
        if keyboard.is_pressed('esc') and keyboard.is_pressed('q'):
            print("Exiting...")
            deactivate_program()  # Unblock keys before exiting
            close_overlay()  # Close overlay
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
            # Handle number keys 1-9 - now moves AND recurses automatically
            for num in range(1, 10):
                if keyboard.is_pressed(str(num)):
                    moveAndRecurseToGridBox(num)
                    # Wait for key release to avoid multiple triggers
                    while keyboard.is_pressed(str(num)):
                        pass
            
            # Mouse button controls - NEW KEYS: z=LMB, x=MMB, c=RMB, s=hold
            if keyboard.is_pressed('z'):
                click_mouse_button('z')
                while keyboard.is_pressed('z'):
                    pass
            
            if keyboard.is_pressed('c'):
                click_mouse_button('c')
                while keyboard.is_pressed('c'):
                    pass
            
            if keyboard.is_pressed('x'):
                click_mouse_button('x')
                while keyboard.is_pressed('x'):
                    pass
            
            # Hold down key (s) - when pressed, hold the last used mouse button
            # 's' for sticky/hold function
            if keyboard.is_pressed('s'):
                # Check which mouse button was last clicked to hold it
                # For simplicity, we'll hold left button when 's' is pressed
                if not mouse_button_held:
                    hold_mouse_button('z')  # Hold left mouse button
                while keyboard.is_pressed('s'):
                    pass
            
            # Release any held mouse button when 's' is released
            if mouse_button_held and not keyboard.is_pressed('s'):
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
            
            # Go back a level (shift+tab)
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
                
                # Update overlay
                update_overlay()
                
                # Wait for key release
                while keyboard.is_pressed('shift+tab'):
                    pass
        
        # Process Tkinter events if overlay exists
        if overlay_window:
            overlay_window.update_idletasks()
            overlay_window.update()
        
        # Small delay to prevent CPU overuse 
        time.sleep(0.01)

except KeyboardInterrupt:
    print("\nProgram interrupted by user")
    deactivate_program()
    close_overlay()
except Exception as e:
    print(f"Unexpected error: {e}")
    deactivate_program()
    close_overlay()