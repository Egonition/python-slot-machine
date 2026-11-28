# Python Slot Machine

An interactive desktop slot machine simulation developed using Python and Tkinter as part of my Web and Software Development coursework at Lakeshore College in 2025.

The application demonstrates object-oriented programming, graphical user interface development, event-driven programming, multithreading, and encrypted data persistence.

## Features

- Interactive graphical user interface
- Three animated slot machine reels
- Four unique slot machine symbols
- Virtual credit management
- Symbol-based payout system
- Background music and sound effects
- Encrypted game-state persistence
- Game reset functionality
- Dynamic button state management

This application is an educational simulation and does not involve real money or financial transactions.

## Screenshot

![Python Slot Machine](docs/screenshots/slot-machine.png)

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Tkinter | Graphical user interface |
| Pygame | Music and sound effects |
| Cryptography | Game-state encryption |
| Threading | Background audio processing |
| Hashlib | Encryption key derivation |

## Installation and Setup

### Prerequisites

- Python 3
- pip
- Tkinter
- Git (optional)

### 1. Clone the repository

```bash
git clone https://github.com/Egonition/python-slot-machine.git
cd python-slot-machine
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
python main.py
```

Run the application from the project root directory so the image and audio assets can be located correctly.

## How to Play

1. Start the application.
2. Click the Spin button to spin the reels.
3. Each spin uses virtual credits.
4. Match symbols to receive a payout.
5. Continue playing until you run out of credits or reset the game.

## Project Structure

```text
python-slot-machine/
├── assets/
│   ├── sounds/
│   ├── bell.png
│   ├── cherry.png
│   ├── diamond.png
│   └── lemon.png
├── docs/
│   └── screenshots/
│       └── slot-machine.png
├── gui.py
├── machine.py
├── main.py
├── reel.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Application Components

| File | Responsibility |
|---|---|
| main.py | Application entry point and window initialization |
| gui.py | Graphical interface, animations, and user interactions |
| machine.py | Game logic, credits, payouts, audio, and save management |
| reel.py | Individual reel behavior and randomized symbol selection |

## Data Persistence

The application saves virtual credits and previous reel results to a local `savegame.dat` file using Fernet encryption.

The encryption key is derived from the operating system username. This implementation was created for educational purposes and is not intended to protect sensitive information in a production environment.

## Learning Outcomes

Through this project, I gained practical experience with:

- Object-oriented programming and class design
- Desktop application development
- Event-driven programming
- Multithreading and background audio processing
- File handling and data persistence
- Encryption and hashing
- Exception handling
- Modular application architecture

## Future Improvements

- Improve encryption key management
- Improve game reset and save-state handling
- Improve cross-platform compatibility
- Improve asset path handling
- Add automated unit tests
- Add configurable audio settings

## Author

**Brandon Rehme**

Web and Software Development  
Lakeshore College

- [Professional Portfolio](https://egonition.com)
- [GitHub Profile](https://github.com/Egonition)