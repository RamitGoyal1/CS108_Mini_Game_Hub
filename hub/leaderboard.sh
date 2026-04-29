
#!/bin/bash

# print the table header
echo "________________LEADERBOARD______________"
echo "-----------------CONNECT 4---------------"
printf "| %-12s | %-5s | %-6s | %-10s |\n" "player" "wins" "loss" "w/l ratio"
echo "-----------------------------------------"

# get a unique list of players from the first column
cut -f 1 -d ',' history.csv | sort | uniq > players.txt

while read -r player; do
    # count occurrences in winner and loser columns for connectfour
    wins=$(grep "ConnectFour" history.csv | cut -d ',' -f 1 | grep -c "^$player$")
    loss=$(grep "ConnectFour" history.csv | cut -d ',' -f 2 | grep -c "^$player$")

    # handle division by zero and calculate ratio
    if [[ $loss -eq 0 ]]; then
        ratio="n/a"
    else
        ratio=$(echo "scale=2; $wins / $loss" | bc)
    fi

    # print the aligned row
    printf "| %-12s | %-5s | %-6s | %-10s |\n" "$player" "$wins" "$loss" "$ratio"

done < players.txt

echo "-----------------------------------------"

# remove temporary player list
rm players.txt



