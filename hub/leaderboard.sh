echo "________________LEADERBOARD______________"
echo "-----------------CONNECT 4---------------"
echo "|   PLAYER   | WINS | LOSSES | WIN/LOSS |"
echo "-----------------------------------------"
cut -f 1 -d ',' history.csv|uniq -u >players.txt
touch wins.txt loss.txt final_leaderboard.txt
while read -r line; do
    grep  "ConnectFour" history.csv|cut -d ',' -f 1|grep -c $line>>wins.txt
    grep  "ConnectFour" history.csv|cut -d ',' -f 2|grep -c $line>>loss.txt
done < players.txt
paste players.txt wins.txt loss.txt > leaderboard.txt
while read -r line; do
    wins=$(echo $line|cut -f 2 -d ' ')
    losses=$(echo $line|cut -f 3 -d ' ')
    if [[ $losses -eq 0 ]]; then

        ratio="N/A"
    else
        ratio=$(echo "scale=2; $wins / $losses" | bc)
    fi
    echo "$line $ratio" >> final_leaderboard.txt
done < leaderboard.txt
cat final_leaderboard.txt

rm wins.txt loss.txt players.txt leaderboard.txt final_leaderboard.txt   

     
    
    



