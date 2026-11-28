# Python Slot Machine

![Python Tests](https://github.com/Egonition/python-slot-machine/actions/workflows/tests.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![GUI](https://img.shields.io/badge/GUI-Tkinter-green)
![Testing](https://img.shields.io/badge/Testing-unittest-orange)

An interactive desktop slot machine simulation developed using Python and Tkinter as part of my Web and Software Development coursework at Lakeshore College in 2025.

The project was revisited in 2026 to improve code quality, data persistence, error handling, and application reliability.

## Features

- Interactive graphical user interface
- Three animated slot machine reels
- Four unique slot machine symbols
- Virtual credit management
- Symbol-based payout system
- Background music and sound effects
- Encrypted game-state persistence
- Automatic saving and loading
- Game reset functionality
- Dynamic button state management
- Graceful handling of audio failures
- Saved game data validation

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
| Pathlib | File and directory management |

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

## How to Play

1. Start the application with 10 virtual credits on a new game.
2. Click the Spin button to spin the reels.
3. Each spin costs one virtual credit.
4. Match all three symbols to receive a payout.
5. Continue playing until you run out of credits or reset the game.

### Payouts

| Symbol | Credit Reward |
|---|---:|
| Diamond | 50 |
| Bell | 20 |
| Lemon | 10 |
| Cherry | 5 |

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
├── tests/
│   └──__init__.py
│   └──test_reel.py
│   └──test_machine.py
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

The application automatically saves virtual credits and reel results using Fernet encryption.

Two local files are generated:

- `savegame.dat` - Encrypted game state
- `savegame.key` - Randomly generated encryption key

Saved data is validated before loading. Temporary file replacement is used to reduce the risk of save file corruption.

Both files are excluded from version control.

This encryption implementation is intended for educational purposes and is not designed to protect sensitive production data.

## Project Improvements

The original academic project was revisited in 2026 to implement the following improvements:

- Replaced predictable encryption keys with randomly generated keys
- Improved game reset functionality
- Added saved game data validation
- Improved save file reliability
- Removed unnecessary audio threads
- Improved asset path handling
- Added graceful audio error handling
- Removed duplicate image loading
- Improved application shutdown behavior
- Improved code readability and documentation

## Automated Testing

The project includes 25 automated unit tests written using Python's built-in `unittest` framework.

The tests cover:

- Reel initialization and randomized symbol selection
- Credit management
- Winning payouts
- Insufficient credit handling
- Game reset functionality
- Encryption key generation and reuse
- Save and load functionality
- Corrupted and invalid saved data handling

Tests use temporary directories and mocked dependencies to prevent modifications to actual saved game data and eliminate the need for audio playback or a graphical interface.

### Run All Tests

```bash
python -m unittest discover -s tests -v
```

### Test Structure

```text
tests/
├── __init__.py
├── test_reel.py
└── test_machine.py
```

### Continuous Integration

GitHub Actions automatically executes the unit tests whenever
changes are pushed to the main branch or a pull request is opened.

The workflow tests the application using Python 3.11, 3.12,
and 3.13 in a Linux environment.

This helps identify regressions and dependency compatibility
issues before changes are integrated into the project.

## Learning Outcomes

Through developing and maintaining this project, I gained practical experience with:

- Object-oriented programming
- Desktop application development
- Event-driven programming
- Graphical user interface development
- Multimedia integration
- File handling and data persistence
- Data encryption and validation
- Exception handling
- Code refactoring
- Software maintenance
- Modular application architecture
- Automated unit testing
- Mocking dependencies
- Continuous integration (CI)
- GitHub Actions
- Automated cross-version compatibility testing

## Future Improvements

- Add configurable audio settings
- Add additional game statistics
- Improve interface accessibility
- Package the application as a standalone executable

## Media Assets

The application uses AI-generated artwork and procedurally
generated music and sound effects created specifically
for this project.

See [ASSETS.md](ASSETS.md) for additional information
regarding asset provenance.

## Author

**Brandon Rehme**

Web and Software Development  
Lakeshore College

- [Professional Portfolio](https://egonition.com)
- [GitHub Profile](https://github.com/Egonition)