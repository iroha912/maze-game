README for Thinking Maze Game (CS167 Final Project)


How to Run
----------
1. Copy all source files into a single directory:
   - main_game.py
   - visual_game.py
   - graphics.py
3. Open a terminal or command prompt and navigate to that directory.
4. Run the game by executing:
   python3 main_game.py
5. A window titled "Thinking Maze Game" will appear.
6. Follow on-screen instructions: pick up keys, avoid pits, enter N/E/S/W to move.


Known Bugs and Crashes
----------------------
- Pressing keys other than N/E/S/W (case-insensitive) will be ignored; no feedback is given.
- Closing the window manually during play may raise an exception.
- On some systems, the final pop-up may require two clicks to both close the dialog and exit.
- If you resize the window manually, graphics may misalign.


File Structure
--------------
cs167project/
    main_game.py
    visual_game.py
    graphics.py
    README.txt
