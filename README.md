# PyQuake3

Python library for querying Quake 3 servers and sending RCON commands.

## Features

- Query Quake 3 servers for status and player information
- Send RCON commands to manage servers
- Python 3.12+ compatible
- Modern package management with uv

## Requirements

- Python 3.12 or higher
- uv (recommended package manager)

## Installation

### Using uv (recommended)

First, install uv if you haven't already:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then clone and set up the project:

```bash
git clone <repository-url>
cd quake3
uv sync
```

### Using pip

```bash
pip install -e .
```

## Usage

### Basic Example

```python
from pyquake3 import PyQuake3

# Connect to a Quake 3 server
server = PyQuake3(server='localhost:27960', rcon_password='your_password')

# Get server status
server.update()

print(f"Server: {server.values['sv_hostname']}")
print(f"Map: {server.values['mapname']}")
print(f"Players: {len(server.players)}")

# Print player information
for player in server.players:
    print(f"{player.name} - Frags: {player.frags}, Ping: {player.ping}ms")
```

### RCON Commands

```python
# Get detailed player information
server.rcon_update()

for player in server.players:
    print(f"{player.name} - IP: {player.address}")

# Send RCON commands
server.rcon('map q3dm1')
server.rcon('bigtext "Welcome to the server"')
```

### Running the Example

```bash
# With uv
uv run python example.py

# Or with standard Python
python example.py
```

## API Reference

### PyQuake3

Main class for interacting with Quake 3 servers.

#### Methods

- `__init__(server, rcon_password='')` - Initialize connection to server
- `update()` - Get server status and player list
- `rcon(cmd)` - Send an RCON command
- `rcon_update()` - Get detailed player information via RCON
- `get_address()` - Get server address as string

#### Attributes

- `values` - Dictionary of server variables (after `update()`)
- `players` - List of Player objects

### Player

Represents a player on the server.

#### Attributes

- `num` - Player number
- `name` - Player name
- `frags` - Player frags/score
- `ping` - Player ping in milliseconds
- `address` - Player IP address (from RCON only)
- `bot` - Bot indicator

## Changes from Python 2 Version

This version has been refactored for Python 3.12+ with the following changes:

- Proper bytes/string handling for socket operations
- Updated exception syntax (`except Exception as e`)
- Print statements converted to print() functions
- Modern string formatting with f-strings
- Removed Python 2 style class declarations
- Added modern packaging with pyproject.toml
- Added uv support for package management

## Development

### Setting up development environment

```bash
# Clone the repository
git clone <repository-url>
cd quake3

# Install with uv
uv sync

# Run tests (if available)
uv run pytest
```

### Project Structure

```
quake3/
├── pyquake3.py          # Main library module
├── example.py           # Example usage script
├── pyproject.toml       # Project metadata and dependencies
├── .python-version      # Python version specification
└── README.md           # This file
```

## License

This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.

Copyright (C) 2006-2007 Gerald Kaszuba

## Original Project

Original project information: http://misc.slowchop.com/misc/wiki/pyquake3
