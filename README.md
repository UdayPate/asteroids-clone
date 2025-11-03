# Asteroids Game

A classic Asteroids-style arcade game built with Python and Pygame. Destroy asteroids, avoid collisions, and try to achieve the highest score!

## Features

- **Classic Asteroids Gameplay**: Navigate your ship through space and destroy incoming asteroids
- **Scoring System**: Earn points based on asteroid size (smaller asteroids = more points)
- **Multiple Lives**: Start with 3 lives and respawn after death
- **Respawn System**: 2-second respawn timer with visual countdown
- **Smooth Controls**: Responsive ship movement and shooting mechanics
- **Dynamic Asteroid Spawning**: Asteroids continuously spawn from screen edges

## Installation

### Prerequisites

- Python 3.12 or higher
- pip or uv package manager

### Setup

1. Clone or download this repository

2. Install dependencies using one of the following methods:

   **Using uv (recommended):**
   ```bash
   uv sync
   ```

   **Using pip:**
   ```bash
   pip install pygame==2.6.1
   ```

## How to Run

**Using uv:**
```bash
uv run python main.py
```

**Using Python directly:**
```bash
python main.py
```

## Controls

- **W** - Move forward
- **S** - Move backward
- **A** - Rotate left
- **D** - Rotate right
- **SPACE** - Shoot
- **ESC/Close Window** - Quit game

## Game Mechanics

### Scoring System

Points are awarded when you destroy asteroids with your bullets:
- **Large Asteroids** (radius ≥ 60): 20 points
- **Medium Asteroids** (radius ≥ 40): 50 points
- **Small Asteroids** (radius < 40): 100 points

*Smaller asteroids are worth more points, rewarding skillful play!*

### Lives and Respawn

- Start with **3 lives**
- When you collide with an asteroid:
  - You lose one life
  - Your ship is destroyed
  - A 2-second respawn countdown begins
  - Asteroids continue moving during respawn
  - You can still destroy asteroids (and score points) during respawn
- When all lives are lost, the game ends and displays your final score

### Asteroid Behavior

- Asteroids spawn from random screen edges
- When destroyed, large/medium asteroids split into smaller pieces
- Small asteroids are destroyed completely
- Asteroids move at varying speeds and angles

## Project Structure

```
python_game/
├── main.py              # Main game loop and game state management
├── player.py            # Player ship class (movement, rotation, shooting)
├── asteroid.py          # Asteroid class (movement, splitting)
├── asteroidfield.py     # Asteroid spawning system
├── shot.py              # Bullet/projectile class
├── circleshape.py       # Base class for circular game objects
├── constants.py         # Game configuration constants
├── pyproject.toml       # Project dependencies
└── README.md            # This file
```

## Code Architecture

### Main Game Loop (`main.py`)

The game follows a standard game loop:
1. **Event Handling** - Process user input and window events
2. **Update** - Update all game objects (player, asteroids, bullets)
3. **Collision Detection** - Check collisions between player-asteroids and bullets-asteroids
4. **Rendering** - Draw all game objects and UI elements

### Class Hierarchy

```
CircleShape (base class)
├── Player
├── Asteroid
└── Shot
```

All game objects inherit from `CircleShape`, which provides:
- Position and velocity tracking
- Collision detection
- Integration with Pygame sprite groups

### Sprite Groups

The game uses Pygame sprite groups for efficient object management:
- `updatable` - All objects that need updating each frame
- `drawable` - All objects that need rendering
- `asteroids` - All asteroid instances
- `bullets` - All bullet instances

## Configuration

Game constants can be adjusted in `constants.py`:

- **Screen Dimensions**: `SCREEN_WIDTH`, `SCREEN_HEIGHT`
- **Asteroid Settings**: `ASTEROID_MIN_RADIUS`, `ASTEROID_KINDS`, `ASTEROID_SPAWN_RATE`
- **Player Settings**: `PLAYER_RADIUS`, `PLAYER_SPEED`, `PLAYER_TURN_SPEED`
- **Scoring**: `SCORE_LARGE_ASTEROID`, `SCORE_MEDIUM_ASTEROID`, `SCORE_SMALL_ASTEROID`
- **Lives**: `PLAYER_STARTING_LIVES`, `RESPAWN_DELAY`

## Requirements

- Python 3.12+
- pygame 2.6.1

## License

This project is open source. 

Enjoy the game!

