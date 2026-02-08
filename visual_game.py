#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Author username(s): konishii
Date: Apr 26 10:05:44 2025
Assignment number: Final Project
Assignment title: Thinking Maze Game
"""

from graphics import GraphWin, Point, Rectangle, Text, Entry


def create_window(width, height, cell_size, margin, info_box_height, input_box_height):
    """
    Create and return a GraphWin large enough to hold the maze grid,
    the hint/info bar, and the input prompt area.

    Parameters
    ----------
    height : int
        The height of the maze (number of rows).
    width : int
        The width of the maze (number of columns).

    Returns
    -------
    GraphWin
        A window titled 'Thinking Maze Game' with appropriate dimensions.
    """
    win_width = width * cell_size + margin * 2
    win_height = height * cell_size + info_box_height + input_box_height + margin * 2
    win = GraphWin("Thinking Maze Game", win_width, win_height)
    win.setBackground("white")
    return win


def draw_maze(win, player_pos, width, height, cell_size, margin, info_box_height, input_box_height):
    """
    Draw the maze grid and the player marker at the specified position.

    Parameters
    ----------
    win : GraphWin
        The window on which to draw.
    player_pos : list of int
        Current player coordinates [x, y] within the grid.
    height : int
        The height of the maze (number of rows).
    width : int
        The width of the maze (number of columns).
    """
    
    # Draw maze grid centered by margin
    for y in range (height):
        for x in range(width):
            x1 = margin + x * cell_size
            y1 = margin + y * cell_size
            x2 = x1 + cell_size
            y2 = y1 + cell_size
            
            # places each square stepping by cell_size
            cell = Rectangle(Point(x1, y1), Point(x2, y2))
            cell.setWidth(1)
            cell.setOutline("black")
            cell.setFill("white")
            cell.draw(win)
            
            # Draw player marker
            if [x, y] == player_pos:
                marker = Text(Point((x1 + x2)/2, (y1 + y2)/2), "P")
                marker.setSize(16)
                marker.draw(win)
            
                
def draw_event(win, width, height, text, cell_size, margin, info_box_height, input_box_height):
    """
    Show the pop-up with text, then wait for a click.

    Parameters
    ----------
    win : GraphWin
        The window on which to display.
    height : int
        The height of the maze (number of rows).
    width : int
        The width of the maze (number of columns).
    text : string
        Event messages.
    """
    # Draw yellow box
    box = Rectangle(
        Point(margin, margin), Point(margin + width * cell_size, margin + 100)
        )
    box.setFill("lightyellow")
    box.setOutline("black")
    box.draw(win)
    
    label = Text(
        Point(margin + width * cell_size / 2, margin + 50), text)
    label.setSize(12)
    label.draw(win)
    win.getMouse()
    box.undraw()
    label.undraw()


def draw_text(win, width, height, text, cell_size, margin, info_box_height, input_box_height):
    """
    Clear the previous hint/info bar and display new text.

    Parameters
    ----------
    win : GraphWin
        The window on which to draw.
    height : int
        The height of the maze (number of rows).
    width : int
        The width of the maze (number of columns).
    text : list or tuple or str
        Hint messages (list/tuple of lines) or single string.
    """
    win_width = width * cell_size + margin * 2
    y1 = margin + height * cell_size + 5
    y2 = y1 + info_box_height
    
    # Erase the previous hint
    clear_box = Rectangle(
        Point(0, y1), Point(win_width, y2)
        )
    clear_box.setFill("white")
    clear_box.setOutline("white")
    clear_box.draw(win)
    
    #turn list-of-hints into one string
    if isinstance(text, (list, tuple)):
        display = "\n".join(text)
    else:
        display = str(text) if text else ""
    
    # Draw display string centered
    label = Text(
        Point(win_width / 2, (y1 + y2) / 2),
        display)
    label.setSize(12)
    label.draw(win)
    
    
def draw_input_box(win, width, height,cell_size, margin, info_box_height, input_box_height):
    """
    Draw a prompt and text entry field for directional input.

    Parameters
    ----------
    win : GraphWin
        The window on which to draw.
    height : int
        The height of the maze (number of rows).
    width : int
        The width of the maze (number of columns).
        
    Returns
    -------
    Entry
        An Entry widget for the player to type their move.
    """
    y1 = margin + height * cell_size + info_box_height
    
    # Draw Prompt
    prompt = Text(
        Point(margin + width * cell_size / 2, y1 + 10),
        "Enter direction (N/E/S/W): "
        )
    prompt.setSize(12)
    prompt.draw(win)
    
    # Draw entry
    entry = Entry(Point(margin + width * cell_size / 2, y1 + 30), 10)
    entry.setFill("lightgray")
    entry.draw(win)
    return entry


def get_direction_input(win):
    """
    Wait for a single keypress and return it lowercased.

    Parameters
    ----------
    win : GraphWin
        The window from which to capture key input.

    Returns
    -------
    str
        A single character string representing the key pressed.
    """
    key = win.getKey()
    return key.strip().lower()
