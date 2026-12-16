""" config.py
 
"""

from enum import Enum

class Mode(Enum):
    RANDOM = 0,
    DEPTH_FIRST = 1
    BREADTH_FIRST = 2,
    UNIFORM = 3,
    GREEDY= 4,
    A_STAR = 5
    PERCEPTIVE = 6
     # Add more options here

GHOST_FEAR_FACTOR = 10

NOTICE_RANGE = 5

LOOP_DELAY = 250 # reduce this to speed-up the game. (Is in milliseconds)

# The code we have provided, creates two pacmen. Both of them select RANDOM headings.
# The length of the PACMEN_MODES array determines how many pacmen are created (and the content controls what mode the pacmen are in).
# You will want to change this when evaluating your approaches.
PACMEN_MODES = [Mode.DEPTH_FIRST, Mode.BREADTH_FIRST, Mode.UNIFORM, Mode.GREEDY, Mode.A_STAR,  Mode.PERCEPTIVE] 

MAX_LIVES = 3

NUMBER_OF_PELLETS = 150

GHOSTS_MODES = [Mode.UNIFORM] * 7

LEVEL = 1

# see map.py for the different levels. We have provided you with 2 levels (you can create more).
if LEVEL == 0:
    NUMBER_OF_COLUMNS = 25
    NUMBER_OF_ROWS = 10
elif LEVEL == 1:
    NUMBER_OF_COLUMNS = 30
    NUMBER_OF_ROWS = 20
else:
    NUMBER_OF_COLUMNS = 30
    NUMBER_OF_ROWS = 20
