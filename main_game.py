#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Author username(s): konishii
Date: Apr 26 10:05:44 2025
Assignment number: Final Project
Assignment title: Thinking Maze Game

Citations and acknowledgments:
* Some code from _Discovering Computer Science_, section 6.1, by Jessen Havill
"""

import random
import visual_game as vis


"""---------- Basic Setup ----------"""

def random_pos(width, height, occupied=[]):
    """
    Return a random (x, y) position not in occupied list.

    Parameters
    ----------
    height : int
        The height of the maze (number of rows).
    width : int
        The width of the maze (number of columns).
    occupied : list
        List of positions already occupied (default is an empty list).

    Returns
    -------
    list
        A list representing a random [x, y] position not in occupied.
    """
    while True:
        x = random.randint(0, width - 1)
        y  = random.randint(0, height - 1)
        if [x, y] not in occupied:
            return [x, y]

   
def hint(player_pos, inventory, key_pos, door_pos, pit_pos):
    """
    Show hints about nearby objects based on the player's position.

    Parameters
    ----------
    player_pos : list
        The current position of the player.
    inventory : list
        The list of items the player currently has.
    key_pos : list
        The position of the key.
    door_pos : list
        The position of the door.
    pit_pos : list
        The position of the pit.

    Returns
    -------
    None
    """
    px, py = player_pos
    hint_text = []

    def distance(obj_pos):
        # Return the distance between the object and the player
        return abs(obj_pos[0] - px) + abs(obj_pos[1] - py)

    if distance(key_pos) <= 2 and "key" not in inventory:
        hint_text.append("[!] You sense a key nearby...")
    if distance(door_pos) <= 2:
        hint_text.append("[!] You sense a door nearby...")
    if distance(pit_pos) <= 2:
        hint_text.append("[!] You sense a pit nearby... Be careful!")
    return hint_text


"""---------- Main Game Loop ----------"""

def play(height, width):
    """
    Run the Thinking Maze game.

    Parameters
    ----------
    height : int
        The height of the maze (number of rows).
    width : int
        The width of the maze (number of columns).

    Returns
    -------
    None
        The function runs the game loop, and ends when the player escapes or falls into a pit.
    """
    cell_size = 60
    margin = 20
    info_box_height = 40
    input_box_height = 30
    
    # Randomly generate positions
    player_pos = random_pos(width, height)
    key_pos = random_pos(width, height, occupied=[player_pos])
    pit_pos = random_pos(width, height, occupied=[player_pos, key_pos])
    door_pos = random_pos(width, height, occupied=[player_pos, key_pos, pit_pos])
    
    # Create the game window
    win = vis.create_window(width, height, cell_size, margin, info_box_height, input_box_height)
    
    # Show the intro instruction
    intro_text = (
        "=== Thinking Maze ===\n"
        "Escape from the maze!\n"
        "- Pick up the key to open the door\n"
        "- Falling into a pit means game over\n"
        "- If an object is within 2 steps, you will receive a hint.\n"
        "- Enter N / E / S / W to move"
        )
    vis.draw_event(win, width, height, intro_text, cell_size, margin, info_box_height, input_box_height)
    
    inventory = []
    has_won = False
    
    # Start the game loop
    while not has_won:
        # Draw the maze player
        vis.draw_maze(win, player_pos, width, height, cell_size, margin, info_box_height, input_box_height)
        
        # Create a hint message
        hint_text = hint(player_pos, inventory, key_pos, door_pos, pit_pos)
        vis.draw_text(win, width, height, hint_text, cell_size, margin, info_box_height, input_box_height)
        
        # Draw an input box and get an input
        vis.draw_input_box(win, width, height, cell_size, margin, info_box_height, input_box_height)
        move = vis.get_direction_input(win)
        
        # Update the player's position based on input
        [px, py] = player_pos
        if move == "n" and py > 0:
            player_pos[1] -= 1
        elif move == "s" and py < height - 1:
            player_pos[1] += 1
        elif move == "w" and px > 0:
            player_pos[0] -= 1
        elif move == "e" and px < width - 1:
            player_pos[0] += 1
        else:
            no_direction = "You can't move in that direction!"
            vis.draw_event(win, width, height, no_direction, cell_size, margin, info_box_height, input_box_height)
            continue

        # Picking up the key
        if player_pos == key_pos and "key" not in inventory:
            found_key = "🔑You picked up the key!"
            vis.draw_event(win, width, height, found_key, cell_size, margin, info_box_height, input_box_height)
            inventory.append("key")
            continue
        
        # Handling the door
        if player_pos == door_pos:
            # Opening the door
            if "key" in inventory:
                open_door = (
                    "You used the key and opened the door.\n" 
                    "🎉You escaped the maze!🎉\n"
                    )
                vis.draw_event(win, width, height, open_door, cell_size, margin, info_box_height, input_box_height)
                has_won = True
                break
            # THe door locked
            else:
                door_locked = "🚪 The door is locked. You need a key."
                vis.draw_event(win, width, height, door_locked, cell_size, margin, info_box_height, input_box_height)
                continue
        
        # Falling in the pit
        if player_pos == pit_pos:
            fell_pit = "😢You fell into a pit! Game over...😢"
            vis.draw_event(win, width, height, fell_pit, cell_size, margin, info_box_height, input_box_height)
            break
        
    win.getMouse()
    win.close()
        
    
if __name__ == "__main__":
    height = 5
    width = 5
    play(height, width)
    