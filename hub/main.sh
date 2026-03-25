#!/bin/bash
# main.sh 

# Define the file where user credentials will be stored 
USERS_FILE="users.tsv"

# Ensure the users file exists before we try to read from or write to it
# The ! -f checks if the file does NOT exist, and touch creates an empty one if so
if [ ! -f "$USERS_FILE" ]; then
    touch "$USERS_FILE"
fi

# Function to hash a password using sha256sum 
hash_password() {
    # 'echo -n' prevents adding a newline character which would change the hash.
    # 'awk '{print $1}'' extracts just the hash string, ignoring the trailing filename output by sha256sum.
    echo -n "$1" | sha256sum | awk '{print $1}'
}

# Function to authenticate or register a user. This takes one argument: the player number (1 or 2)
authenticate_user() {
    local player_num=$1
    local username
    local password
    local is_authenticated=false

    
# The function is to be completed.
}

echo "=== Mini Game Hub Authentication ==="

# Call the authentication function for both players 
authenticate_user 1
authenticate_user 2

echo "Launching game hub..."

# Launch the Python game engine, passing both authenticated usernames as command-line arguments
python3 game.py "$PLAYER1" "$PLAYER2"
