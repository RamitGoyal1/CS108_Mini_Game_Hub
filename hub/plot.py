import matplotlib.pyplot as plt
import csv

def show_stats():
    # lists to store data from file
    games = []
    winners = []

    # try opening the file to read history
    try:
        with open('hub/history.csv', 'r') as f:
            reader = csv.reader(f)
            for row in reader:
                # row[0] is winner, row[2] is game name
                if len(row) >= 3:
                    winners.append(row[0])
                    games.append(row[2])
    except:
        print("no history.csv found yet!")
        return

    # if no games played, nothing to show
    if not games:
        return

    # pie chart for popular game
    # count how many times each game name appears
    game_counts = {}
    for g in games:
        game_counts[g] = game_counts.get(g, 0) + 1

    # prepare labels and sizes for pie
    labels_pie = list(game_counts.keys())
    sizes_pie = list(game_counts.values())

    plt.figure(figsize=(10, 5))

    # first subplot for pie
    plt.subplot(1, 2, 1)
    plt.pie(sizes_pie, labels=labels_pie, autopct='%1.1f%%', startangle=140)
    plt.title("most played games")

    # bar chart for top winners
    # count how many wins each player has
    win_counts = {}
    for w in winners:
        if w != "Draw": # dont count draws as player
            win_counts[w] = win_counts.get(w, 0) + 1

    # sort them to get the biggest winners first
    sorted_winners = sorted(win_counts.items(), key=lambda x: x[1], reverse=True)
    # take top 5 only
    top_5 = sorted_winners[:5]

    names_bar = [x[0] for x in top_5]
    counts_bar = [x[1] for x in top_5]

    # second subplot for bar
    plt.subplot(1, 2, 2)
    plt.bar(names_bar, counts_bar, color='skyblue')
    plt.xlabel("players")
    plt.ylabel("total wins")
    plt.title("top 5 winners")

    # layout fix and show window
    plt.tight_layout()
    plt.show()
    plt.savefig("plotfig.png")

if __name__ == "__main__":
    show_stats()
