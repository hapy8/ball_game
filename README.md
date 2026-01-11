# Pong Game

A classic implementation of the Pong arcade game using Python and Pygame.

## Description

This project is a recreation of the classic Pong game where two players control paddles to hit a ball back and forth. The player can control the right paddle using the UP and DOWN arrow keys, while the left paddle is controlled by a simple AI opponent.

## Features

- Classic Pong gameplay
- Player vs AI mode
- Smooth paddle controls
- Score tracking (ball resets when it hits side walls)
- Clean, minimalist visual design

## Requirements

- Python 3.x
- Pygame library

## Installation

1. Make sure you have Python installed on your system.
2. Install Pygame using pip:
   ```
   pip install pygame
   ```

## How to Play

1. Run the game:
   ```
   python pong/pong_ball.py
   ```
2. Controls:
   - UP Arrow Key: Move your paddle (right side) up
   - DOWN Arrow Key: Move your paddle (right side) down

## Game Rules

- Prevent the ball from passing your paddle
- Each time the ball passes a paddle, the game restarts with the ball in the center
- The AI opponent automatically follows the ball

## Project Structure

```
.
├── pong/
│   └── pong_ball.py    # Main game implementation
└── README.md           # This file
```

## Code Organization

The game is implemented using object-oriented programming with a `PongGame` class that encapsulates all game functionality:

- **Game Initialization**: Screen setup, game objects, and initial parameters
- **Game Loop**: Main loop that handles events, updates game state, and renders graphics
- **Ball Physics**: Movement, collision detection, and restart mechanics
- **Player Controls**: Paddle movement with boundary checking
- **AI Opponent**: Simple AI that follows the ball vertically

## Future Improvements

Possible enhancements for future versions:
- Add score tracking and display
- Implement two-player mode
- Add sound effects
- Create different difficulty levels for AI
- Add visual enhancements and animations

## License

This project is open source and available under the MIT License.