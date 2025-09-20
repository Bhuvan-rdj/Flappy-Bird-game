# Flappy Bird Game

A Python implementation of the classic Flappy Bird game using pygame.

## Features

- **Bird Physics**: Realistic gravity simulation with jump mechanics
- **Pipe System**: Randomly generated pipes with gaps to fly through
- **Collision Detection**: Precise collision detection between bird and pipes/ground
- **Scoring System**: Score points by successfully passing through pipes
- **Game States**: Game over screen with restart functionality

## How to Play

1. **Space Bar**: Make the bird jump/flap
2. **Objective**: Navigate through the gaps between pipes without hitting them
3. **Scoring**: Each pipe you pass through increases your score
4. **Game Over**: Hit a pipe, the ground, or the ceiling to end the game
5. **Restart**: Press Space Bar when game over to play again

## Installation

1. Install Python 3.7 or higher
2. Install pygame:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Game

```bash
python flappy_bird.py
```

## Game Controls

- **SPACE**: Jump/Flap (also restarts game when game over)
- **ESC/Close Window**: Exit the game

## Game Mechanics

- **Gravity**: The bird constantly falls due to gravity
- **Jump**: Pressing space gives the bird upward velocity
- **Pipe Generation**: Pipes spawn randomly with varying gap positions
- **Collision**: Game ends if bird touches pipes, ground, or ceiling
- **Scoring**: Points awarded for each pipe successfully passed

Enjoy playing Flappy Bird!
