
# Shadow Circuit

A unique cyber-maze game built with PyGame for the Coscengers Challenge.

## Features
- Dynamic neon maze
- Player avatar with smooth movement and animation
- Moving firewalls (enemies) with patrol and chase AI
- Data packets (collectibles)
- Power-ups (speed boost, invisibility)
- Logic gate puzzles (AND/OR/XOR) with interactive UI
- Score, timer, and HUD
- Win/lose conditions and end screens
- Sound effects (add .wav files for full experience)

## Setup
1. Install Python 3.x
2. Install dependencies in your virtual environment:
   ```bash
   pip install pygame numpy
   ```
3. (Optional) Add sound files (`collect.wav`, `powerup.wav`, `win.wav`, `lose.wav`) to the `shadow_circuit` folder for sound effects.
4. Run the game:
   ```bash
   python main.py
   ```

## How to Play
- Use arrow keys to move your avatar through the maze grid.
- Collect all data packets (blue orbs) scattered in the maze.
- Reach the glowing core (cyan square) after collecting all packets to win.
- Avoid firewalls (red blocks); if caught, you restart at the start.
- Pick up power-ups (yellow orbs):
  - S: Speed boost (move faster for a short time)
  - I: Invisibility (enemies ignore you for a short time)
- Solve logic gate puzzles (stand on puzzle gate and press 0 or 1 to answer the challenge).
- Watch the timer at the top right; finish before time runs out.
- Game ends with a win or lose screen.

## Code Structure
- `main.py`: Game entry point and main loop
- `maze.py`: Maze generation and drawing
- `player.py`: Player movement, animation, and effects
- `enemy.py`: Firewall (enemy) AI and collision logic
- `collectible.py`: Data packets and power-up logic
- `puzzle.py`: Logic gate puzzle logic and UI
- `ui.py`: HUD and score/timer display

## Submission & Credits
- Developed for the PyGame Challenge - Coscengers
- Submit your Git repository link with this README and all code files
- For questions or improvements, contact your team leader or contributors
