# Mouse Grid Navigation System

## Overview

Mouse Grid Navigation System is a Python-based tool that provides advanced mouse navigation and control using a recursive grid system. The program overlays a 3x3 grid on your screen and allows you to quickly navigate to any location by pressing number keys, with automatic zooming into selected grid sections for precise control.

## Key Features

- **Recursive Grid Navigation**: Divide the screen into 3x3 grids and zoom into any section
- **Visual Overlay**: Semi-transparent grid overlay showing current navigation boundaries
- **Mouse Control**: Virtual mouse buttons and scroll control via keyboard
- **Non-invasive Operation**: Can be paused/hidden to allow normal computer use
- **Fast Navigation**: Single-key navigation with automatic zooming

## Installation

### Prerequisites
- Python 3.7 or higher
- Windows operating system (due to certain library dependencies)

### Required Libraries
```bash
pip install pyautogui keyboard
```

### Running the Program
```bash
python mouse_grid.py
```

## Controls

### Activation/Deactivation
- **Ctrl+Shift**: Toggle navigation mode (activates/deactivates the overlay)
- **Spacebar**: Pause navigation (hides overlay, keeps program ready)
- **Esc+Q**: Quit program (must press both keys simultaneously)

### Grid Navigation
The program divides your screen into a 3x3 grid matching the numpad layout:

```
7 8 9
4 5 6
1 2 3
```

- **Numbers 1-9**: Move mouse to corresponding grid section AND automatically zoom into it
- **Shift+Tab**: Go back one level (zoom out)

### Mouse Controls
- **z**: Left mouse click
- **c**: Right mouse click  
- **x**: Middle mouse click
- **s**: Hold down left mouse button (press 's' to hold, release 's' to release)
- **Up Arrow**: Scroll up
- **Down Arrow**: Scroll down

## How It Works

### Recursive Grid System
1. When activated, the program divides your entire screen into a 3x3 grid
2. Pressing a number (1-9) moves the mouse to the center of that grid section
3. The program then automatically "zooms in" by making that grid section the new full screen
4. This creates nested grids, allowing for extremely precise mouse positioning
5. Use Shift+Tab to zoom back out to the previous level

### Visual Overlay
- 30% transparent red grid lines
- Number labels in each grid section
- Current recursion level displayed in top-left corner
- Overlay is click-through (doesn't block mouse interaction with applications)

### Input Handling
- When active, navigation keys are blocked from other applications
- When paused/deactivated, all keys function normally
- Mouse clicks use absolute screen coordinates, working correctly at any recursion depth

## Technical Details

### Core Functions

1. **Grid Calculation**: 
   - Continuously tracks virtual screen boundaries based on recursion level
   - Calculates precise pixel coordinates for each grid section

2. **Overlay Management**:
   - Uses Tkinter for transparent overlay window
   - Real-time updates of grid boundaries and labels
   - Non-blocking event processing

3. **Input Handling**:
   - Keyboard input blocking/unblocking based on program state
   - Absolute coordinate calculation for mouse actions
   - Key press/release tracking for hold functionality

### State Management
- **program_active**: Boolean tracking navigation mode
- **mouse_button_held**: Tracks which mouse button is currently held
- **currentRecurseLevel**: Tracks depth of recursion
- **virtualScreenX/Y/Width/Height**: Current navigation boundaries

## Use Cases

### Graphic Design/Editing
- Precise positioning for detailed work
- Quick navigation between different screen areas
- Efficient tool selection with virtual mouse buttons

### Programming/Development
- Fast navigation between different IDE panels
- Precise code selection and editing
- Efficient window management

### Gaming
- Quick camera/character positioning
- Inventory management
- UI navigation

### Accessibility
- Reduced need for precise mouse movements
- Keyboard-only mouse control
- Visual guidance for screen navigation

## Configuration

The program can be customized by modifying these variables:

- **Overlay opacity**: Change `0.3` in `wm_attributes('-alpha', 0.3)`
- **Grid color**: Modify `fill='red'` in overlay drawing functions
- **Navigation speed**: Adjust recursion behavior in `moveAndRecurseToGridBox()`
- **Key bindings**: Change key mappings in the main control logic

## Troubleshooting

### Common Issues

1. **Overlay not appearing**:
   - Ensure Tkinter is properly installed
   - Check for multiple display issues
   - Verify no other fullscreen applications are blocking

2. **Mouse clicks not registering**:
   - Ensure program is active (Ctrl+Shift to activate)
   - Check that target application window is in focus
   - Verify no other input-blocking software is running

3. **Keys not working when active**:
   - This is intentional - navigation keys are blocked from other apps
   - Press Spacebar or Ctrl+Shift to deactivate and restore normal key function

4. **Performance issues**:
   - Reduce overlay update frequency
   - Increase sleep time in main loop (currently 0.01 seconds)

### Limitations
- Windows-only due to keyboard library limitations
- Requires admin privileges for input blocking on some systems
- Overlay may conflict with some fullscreen applications

## Development Notes

### Code Structure
- **Main loop**: Handles keyboard input and program state
- **Overlay functions**: Manage the Tkinter-based visual grid
- **Navigation functions**: Handle grid calculations and mouse movement
- **Mouse control functions**: Translate keyboard input to mouse actions

### Extensibility
The modular design allows for:
- Adding new navigation patterns (4x4, 5x5 grids)
- Implementing custom mouse actions
- Adding visual customization options
- Supporting multiple monitor setups

### Dependencies
- **pyautogui**: Cross-platform mouse and keyboard control
- **keyboard**: Hook and simulate keyboard events
- **tkinter**: GUI creation for the overlay (comes with Python)

## Safety Features

- **Exit confirmation**: Requires Esc+Q to prevent accidental quitting
- **Automatic cleanup**: Releases all blocked keys and mouse buttons on exit
- **Error handling**: Graceful degradation if overlay fails
- **State preservation**: Remembers navigation level when pausing/resuming

## Future Enhancements

Potential improvements include:
- Configurable grid sizes (2x2, 4x4, etc.)
- Customizable key bindings via config file
- Multiple monitor support
- Screen region selection (not fullscreen)
- Performance optimizations for overlay updates
- Recording and playback of navigation sequences

## License

This project is provided as-is for educational and personal use. Users are responsible for complying with local laws and regulations regarding automation software.