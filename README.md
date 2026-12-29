# Maze Solver

AI-assisted educational Python project for practicing recursive depth-first maze
generation, backtracking, and graphical visualization. This is a standalone
practice artifact, not a production Voidsmith service.

## Run

Python 3.10+ with Tkinter is required. On Linux use your distribution's
matching Tkinter package; see your Python installation documentation.
No third-party Python packages, account, network service, or credentials are required.

    python3 main.py
    python3 tests.py -v

The GUI draws a randomized perfect maze, then shows the solver's forward path
in red and backtracking in gray. The optional seed in the Maze constructor is
for repeatable debugging. The default 12 by 16 maze is intentionally small:
recursive traversal is bounded by Python's recursion limit. The unit suite
also exercises a 20 by 30 maze, symmetric walls, connectivity, repeatability,
and an intentionally blocked maze. The GUI tests use a real Tk display;
run them individually on a desktop or with your local Xvfb-backed display.

Original educational implementation; no course solution files or third-party
source are included. Tkinter is part of Python's standard library.
