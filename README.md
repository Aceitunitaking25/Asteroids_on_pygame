# Asteroids - OOP Game Implementation

This project is a recreation of the classic arcade game *Asteroids*, built using Python and the Pygame library. The primary objective of this development was to apply Object-Oriented Programming (OOP) principles in a real-world, interactive application.

The goal of this project is not to focus on game design or physics engines, but rather to demonstrate how to structure a multi-file Python application and manage state using classes and objects.

This project served as a practical exercise in reading technical documentation (Pygame) and implementing complex object interactions within a structured software architecture.

## Core Implementation

The game architecture relies on several key OOP concepts:

- **Class Inheritance:** A base `CircleShape` class (inheriting from `pygame.sprite.Sprite`) serves as the foundation for all game entities (Player, Asteroids, Shots), ensuring consistent hitbox logic.
- **Encapsulation:** Game logic is encapsulated within specific classes. The `Player` class manages input and movement, while the `Asteroid` class handles velocity and splitting mechanics.
- **State Management:** The game loop manages the state of multiple objects simultaneously using Pygame's `Group` containers (`updatable`, `drawable`).
- **Polymorphism:** Different game objects implement their own versions of `update()` and `draw()` methods, allowing the main loop to process them uniformly.

## Technical Highlights

- **Modular Design:** The codebase is split across multiple files (`main.py`, `player.py`, `asteroid.py`, `shot.py`) to promote maintainability and separation of concerns.
- **Vector Arithmetic:** Utilization of `pygame.Vector2` for handling movement, rotation, and velocity calculations.
- **Collision Detection:** Implementation of circle-based collision logic to handle interactions between the player, shots, and asteroids.
