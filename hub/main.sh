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

    # Loop continuously until the user successfully logs in or registers
    while [ "$is_authenticated" = false ]; do
        # Prompt for username
        read -p "Player $player_num Username: " username
        
        # Prompt for password. The '-s' flag hides the input on the screen for security.
        read -s -p "Player $player_num Password: " password
        echo "" # Print a newline since 'read -s' suppresses the Enter key's newline

        # Hash the entered password to compare against stored data 
        local hashed_pw=$(hash_password "$password")

        # Search for the exact username in the first column of the TSV file.
        # -F'\t' sets the delimiter to a tab.
        # -v u="$username" passes the bash variable into awk.
        # '$1==u' checks if the first column exactly matches the username.
        local user_record=$(awk -F'\t' -v u="$username" '$1==u' "$USERS_FILE")

        # If user_record is not empty (-n), it means the user was found in the system
        if [ -n "$user_record" ]; then
            
            # Extract the stored hash from the second column using 'cut'
            local stored_hash=$(echo "$user_record" | cut -f2)
            
            # Compare the newly hashed password with the one stored in the file
            if [ "$hashed_pw" == "$stored_hash" ]; then
                echo "Welcome back, $username!"
                is_authenticated=true
                
                # Dynamically set a global variable (PLAYER1 or PLAYER2) to the authenticated username
                eval "PLAYER${player_num}=\"$username\""
            else
                # If the hashes don't match, prompt them to try again 
                echo "Incorrect password. Please try again."
            fi
        else
            # If user_record is empty, the user does not exist. Ask if they want to register. 
            read -p "Username '$username' not found. Register? (y/n): " register_choice
            
            # If the user types 'y' or 'Y', proceed with registration
            if [[ "$register_choice" == "y" || "$register_choice" == "Y" ]]; then
                
                # Append the username and hashed password, separated by a tab (\t), to the file
                echo -e "${username}\t${hashed_pw}" >> "$USERS_FILE"
                
                echo "Registered and logged in as $username!"
                is_authenticated=true
                
                # Dynamically set the global variable
                eval "PLAYER${player_num}=\"$username\""
            fi
        fi
    done
}

echo "=== Mini Game Hub Authentication ==="

# Call the authentication function for both players 
authenticate_user 1
authenticate_user 2

echo "Launching game hub..."

# Launch the Python game engine, passing both authenticated usernames as command-line arguments
python3 hub/game.py "$PLAYER1" "$PLAYER2"
