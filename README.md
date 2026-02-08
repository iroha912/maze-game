# Thinking Maze Game (CS167 Final Project)

A Python maze game where players navigate using directional commands, search for a key, and escape while avoiding obstacles.

## How to Run
1. Download or clone this repository.
2. Make sure the following files are in the same folder:
   - `main_game.py`
   - `visual_game.py`
   - `graphics.py`
3. Open a terminal and navigate to the project folder.
4. Run the game:
5. A window titled "Thinking Maze Game" will appear.
6. Follow the on-screen instructions:
   - Use N / E / S / W to move
   - Find the key and escape the maze
  
## Known Bugs Limitation
- Keys other than N/E/S/W are ignored (no feedback is shown).
- Closing the window during gameplay may raise an exception.
- The final pop-up may require two clicks to fully exit on some systems.
- Resizing the window may cause graphics to misalign.

## File Structure
maze-game/
│── main_game.py
│── visual_game.py
│── graphics.py
│── README.md

## Skills Practiced
- Program structure and modular design
- Debugging and testing user input
- Breaking a large problem into smaller components
