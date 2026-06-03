# 
Pandas Projects
A collection of data analysis projects built with Pandas, NumPy, and Matplotlib. Each project applies real-world data to meaningful questions using vectorised operations, groupby analysis, and data visualisation.
# Projects

Collision Analyser
A physics-based collision analyser modelling elastic and inelastic collisions using Newton's Law of Restitution and conservation of momentum.

Dataset of 53 collisions with mass, velocity, and restitution values
Calculates final velocities p and q for any user-selected collision
Computes kinetic energy before and after for all 53 collisions using vectorised Pandas operations
Classifies collisions as Elastic or Inelastic using a lambda function
Groups by collision type and compares average energy loss using groupby
Scatter plot of energy loss vs coefficient of restitution

Key result: Elastic collisions (e=1) average 0J energy loss. Inelastic collisions average 12.5J energy loss.
Concepts: Vectorised column operations, groupby, lambda classification, Matplotlib scatter plot

Chess Dataset Analyser
A data analysis project using a real Lichess dataset of 20,000+ chess games. Analyses win rates by colour and identifies the strongest openings for white.

Calculates overall win rate by colour (white, black, draw)
Groups games by opening name and calculates win rates using normalised value counts
Filters out openings played fewer than 100 times to remove statistical noise
Identifies top 10 openings with the highest white win rate among popular lines
Bar chart visualisation of results

Key result: Queen's Gambit Refused gives white a 66% win rate among commonly played openings.
Concepts: MultiIndex Series, xs() for index level selection, isin() filtering, sort_values, groupby with normalize

# How to Run
bashpip install pandas numpy matplotlib
python "Pandas Project-1-Collisions.py"
python "Pandas Project-2-Chess Dataset.py"
