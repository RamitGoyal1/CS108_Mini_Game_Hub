#!/bin/bash
# create an empty transparent file
touch tempfile.txt
# storing first argument to the variable game
touch tempfile.txt
game=$1
# print the table header
printf "+------------------------------------------------------------------------+\n|                                                                        |\n| _     __    _    __  __ __    __   _    _    __  __  |\n|| |   | _|  / \  |  _ \| __|  _ \  | _ ) / _ \  / \  |  _ \|  _ \ |\n|| |   |  |   / _ \ | | | |  _| | |) | |  _ \| | | |/ _ \ | |) | | | ||\n|| |_| |_ / __ \| || | |_|  _ <  | |) | || / __ \|  _ <| || ||\n||_|_//   \\_/|__|| \\ |_/ \_//   \\| \\__/ |\n|                                                                        |\n+------------------------------------------------------------------------+\n"
# center align and print game name
printf "+------------------------------------------------------------------------+\n|                                                                        |\n| _     _____    _    ____  _____ ____    ____   ___    _    ____  ____  |\n|| |   | ____|  / \  |  _ \| ____|  _ \  | __ ) / _ \  / \  |  _ \|  _ \ |\n|| |   |  _|   / _ \ | | | |  _| | |_) | |  _ \| | | |/ _ \ | |_) | | | ||\n|| |___| |___ / ___ \| |_| | |___|  _ <  | |_) | |_| / ___ \|  _ <| |_| ||\n||_____|_____/_/   \_\____/|_____|_| \_\ |____/ \___/_/   \_\_| \_\____/ |\n|                                                                        |\n+------------------------------------------------------------------------+\n"
printf "%27s\n" "$game"
echo "----------------------------------------------"
# print table columns using appropriate paddings
printf "| %-12s | %-5s | %-6s | %-10s |\n" "player" "wins" "loss" "w/l ratio"
echo "----------------------------------------------"



# get a unique list of players from the first column
grep  "$game" hub/history.csv |cut -f 1 -d ',' | sort | uniq > players.txt
grep  "$game" hub/history.csv |cut -f 2 -d ',' | sort | uniq >> players.txt 
sort players.txt|uniq > temp_players.txt
mv temp_players.txt players.txt

# iterating through each unique player
while read -r player; do
    # count occurrences in winner and loser columns for connectfour
    wins=$(grep "$game" hub/history.csv | cut -d ',' -f 1 | grep -c "^$player$")
    loss=$(grep "$game" hub/history.csv | cut -d ',' -f 2 | grep -c "^$player$")

    # handle division by zero and calculate ratio
    if [[ $loss -eq 0 ]]; then # loss not equal to zero
        ratio="n/a"
    else
        ratio=$(echo "scale=2; $wins / $loss" | bc)
    fi

    # print the aligned row
    printf "|%-13s |%-6s |%-7s |%-11s |\n" "$player" "$wins" "$loss" "$ratio">>tempfile.txt
done < players.txt
     sort -t '|' -k $2 tempfile.txt
     sort -t '|' -k $2 tempfile.txt

echo "----------------------------------------------"

# remove temporary player list to keep directory clean
rm players.txt
rm tempfile.txt