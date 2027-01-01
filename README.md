# Pacman Search Agents

A Pacman simulation written in Python and Tkinter for CMP2020. Computer-controlled Pacmen using different search strategies compete for pellets while ghosts hunt them. There are no keyboard controls.

## Requirements

- Python 3.8 or later
- Tkinter (included with most Python installers; on some Linux systems install `python3-tk`)

No other packages are needed.

## Getting started

```bash
git clone https://github.com/Icey1320/CMP2020-2627-Assessment_2.git
cd CMP2020-2627-Assessment_2
python game_main.py
```

The game ends when all pellets are eaten or all Pacmen are dead. The number of Pacmen each ghost ate is then printed to the terminal.

## Search modes

| Mode | Behaviour |
|---|---|
| `RANDOM` | Moves in a random open direction |
| `DEPTH_FIRST` | Depth-first search to a pellet; routes can be long |
| `BREADTH_FIRST` | Shortest route to any pellet |
| `UNIFORM` | Uniform cost search; same path lengths as breadth-first, as every step costs 1 |
| `GREEDY` | Targets the nearest pellet by straight-line distance, ranking squares by distance only |
| `A_STAR` | Same target, ranking squares by steps taken plus distance |
| `PERCEPTIVE` | A*-style search towards any pellet, penalising squares near ghosts |

## Ghosts

A ghost chases a Pacman it can see along a row or column, and otherwise moves randomly. After catching one, it turns invisible and returns to its start position using its configured search mode.

## Configuration

Edit `config.py`:

| Setting | Default | Meaning |
|---|---|---|
| `PACMEN_MODES` | Six modes (all but `RANDOM`) | One Pacman is created per entry |
| `GHOSTS_MODES` | 7 x `UNIFORM` | One ghost per entry; use `DEPTH_FIRST`, `BREADTH_FIRST`, `UNIFORM`, `GREEDY` or `A_STAR` |
| `MAX_LIVES` | 3 | Lives per Pacman |
| `NUMBER_OF_PELLETS` | 150 | Random pellets placed |
| `GHOST_FEAR_FACTOR` | 10 | Penalty applied by `PERCEPTIVE` near ghosts |
| `NOTICE_RANGE` | 5 | Depth limit for ghost detection |
| `LOOP_DELAY` | 250 | Milliseconds between turns |
| `LEVEL` | 1 | Map to use: 0 (25 x 10) or 1 (30 x 20) |

To add a level, add a map to `maps.py` and set its size in `config.py`. Use `#` for a wall and `.` for a fixed pellet.

## Project structure

| File | Contents |
|---|---|
| `game_main.py` | Start-up and game loop |
| `agent.py` | Base agent class and search algorithms |
| `pacman.py` | Pacman behaviour and perceptive search |
| `ghost.py` | Ghost behaviour |
| `world.py` | Walls, pellets, agents and movement rules |
| `environment.py` | Tkinter display |
| `node.py` | Search tree node |
| `pose.py` | Grid positions and directions |
| `maps.py` | Level layouts |
| `config.py` | Settings |

## Known issues

- `GREEDY`, `A_STAR` and `PERCEPTIVE` Pacmen can crash the turn when the last pellet has just been eaten.
- Dead Pacmen keep moving, can pass through walls or leave the grid, and are still chased by ghosts.
- The perceptive avoid path marks only squares next to Pacman, not the whole route to the ghost.
- Ghost detection can miss ghosts within range and includes invisible ghosts.
- Random pellets can overlap, so there may be fewer than `NUMBER_OF_PELLETS`.
- Pacmen finish their planned path even if the target pellet has gone.
