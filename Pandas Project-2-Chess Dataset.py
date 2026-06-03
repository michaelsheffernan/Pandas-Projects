import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


df = pd.read_csv("games.csv")

win_rate_by_colour = df.value_counts("winner")

opening_stats = df.groupby("opening_name")[
    "winner"].value_counts(normalize=True)


f_opening_stats = df.value_counts(df["opening_name"]) >= 100

filtered_df = df[df["opening_name"].isin(
    f_opening_stats[f_opening_stats].index)]

white_opening_wins = opening_stats.xs(
    "white", level="winner")
white_opening_wins = white_opening_wins[white_opening_wins.index.isin(
    filtered_df["opening_name"])]
white_opening_wins = white_opening_wins.sort_values(ascending=False)
filtered_white_stats = white_opening_wins.head(10)

plt.bar(filtered_white_stats.index, filtered_white_stats.values)
plt.title('Highest Win Rate of Opening for White')
plt.xlabel('Openings')
plt.ylabel('Win Rate')
plt.show()
