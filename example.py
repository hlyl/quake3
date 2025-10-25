#!/usr/bin/env python3
"""
Example usage of the PyQuake3 library
"""

from pyquake3 import PyQuake3


def main():
    # Connect to a Quake 3 server
    # Replace with your server address and RCON password
    server = PyQuake3(server='localhost:27960', rcon_password='secret')

    # Get server status
    try:
        server.update()

        print(f"The server name of '{server.get_address()}' is {server.values['sv_hostname']}, "
              f"running map {server.values['mapname']} with {len(server.players)} player(s).")

        # Print player information
        for player in server.players:
            print(f"{player.name} with {player.frags} frags and a {player.ping} ms ping")

        # Get detailed player information via RCON
        server.rcon_update()

        for player in server.players:
            print(f"{player.name} ({player.num}) has IP address of {player.address}")

        # Send an RCON command
        server.rcon('bigtext "pyquake3 is great"')

    except Exception as e:
        print(f"Error: {e}")


if __name__ == '__main__':
    main()
