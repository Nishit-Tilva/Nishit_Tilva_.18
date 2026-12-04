team_players = (
    "Rohan Mehta",
    "Kabir Joshi",
    "Devansh Kulkarni",
    "Siddharth Nair",
    "Pranav Deshmukh",
    "Yashwant Rao",
    "Nikhil Chavan",
    "Harshvardhan Pillai",
    "Tarun Verma",
    "Karanbir Gill",
    "Manish Solanki",
)

openers = team_players[:2]
middle_order = team_players[2:7]
last_three = team_players[-3:]
captain = team_players[0]
last_player = team_players[-1]

print("Openers:", openers)
print("Middle order (positions 3 to 7):", middle_order)
print("Last 3 players:", last_three)
print("Captain (first name):", captain)
print("Last player in tuple:", last_player)

team_runs = (48, 19, 74, 32, 12, 56, 8, 27, 15, 4, 6)

highest = team_runs[0]
for runs in team_runs:
    if runs > highest:
        highest = runs

top_scorer_index = team_runs.index(highest)
top_scorer_name = team_players[top_scorer_index]

print("\nHighest score:", highest)
print("Top scorer:", top_scorer_name)

reserves = ("Aniket Sawant", "Deepak Bhardwaj", "Saurabh Pandey")
full_squad = team_players + reserves

print("\nFull squad size:", len(full_squad))
print("Full squad members:")
for member in full_squad:
    print(member)

players_list = list(team_players)
players_list[6] = reserves[0]
team_players = tuple(players_list)

print("\n--- Final Scorecard ---")
total_runs = 0
idx = 0
for player in team_players:
    runs = team_runs[idx]
    print(player + " - " + str(runs))
    total_runs = total_runs + runs
    idx = idx + 1

print("Total runs:", total_runs)
