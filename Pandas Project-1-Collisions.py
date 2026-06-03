import pandas as pd
import numpy as np
import math
import matplotlib.pyplot as plt

collisions = pd.DataFrame({
    "MassA": [2, 2.5, 3, 2, 1, 1.5, 4, 5, 4.35, 2.3, 2, 1, 1.5, 2, 3, 6,
              3, 2, 5, 1.5, 4, 2.5, 3.5, 1, 6, 2, 4, 3, 1.5, 2.5,
              5, 3, 2, 4.5, 1, 3.5, 2, 6, 1.5, 4, 2.5, 3, 1, 5, 2,
              3.5, 4, 1.5, 2, 6, 3, 2.5, 1],
    "MassB": [3, 2.85, 6, 2, 4, 1, 4, 7, 4.35, 3.3, 2, 14, 1.5, 9.81, 3, 6,
              2, 5, 3, 4, 2, 3.5, 1.5, 6, 3, 4, 2, 5, 3, 2,
              4, 1.5, 6, 2, 5, 3, 4.5, 2, 3.5, 1, 6, 2.5, 4, 2, 3,
              1.5, 5, 3, 4.5, 2, 3.5, 1, 6],
    "UA": [8, 10, 6, 2, 0, 1.5, 5, 5, 8.5, 6, 2, 0.5, 1.5, 10, 5, 6,
           4, 7, 3, 5, 8, 2, 6, 1, 9, 3, 5, 4, 2, 7,
           6, 3, 8, 2, 5, 4, 7, 1, 6, 3, 9, 2, 5, 4, 8,
           3, 6, 2, 7, 1, 5, 4, 3],
    "UB": [0, 25, 3, 4, 1, 1.9, 4, 4, 4.35, 0.253, 2, 4, 1.9, 2, 8, 0,
           2, 1, 5, 0, 3, 4, 1, 2, 0, 5, 2, 1, 3, 0,
           2, 4, 1, 3, 0, 2, 1, 4, 0, 5, 1, 3, 0, 2, 1,
           4, 0, 3, 1, 5, 0, 2, 1],
    "e": [0.5, 0.75, 1, 0.666, 0, 0.25, 0.95, 0.7, 0.86, 0.3333, 0.1, 0.56, 1, 0.625, 0.5, 1,
          0.8, 0.4, 1, 0.6, 0.3, 0.9, 0.75, 0, 1, 0.5, 0.65, 0.2, 0.85, 0.45,
          1, 0.7, 0.35, 0.9, 0, 0.55, 0.8, 1, 0.4, 0.75, 0.6, 0, 1, 0.5, 0.3,
          0.95, 0.7, 0.25, 1, 0.6, 0.45, 0.8, 0]
})

# NEL = p-q/u_a - u_b = -e
# momentum = maua + mbub = map + mbq

user_input = int(
    input("Which Collision would you like to analyse?(choose between 0 and 52): "))

ma = collisions["MassA"][user_input]
mb = collisions["MassB"][user_input]
ua = collisions["UA"][user_input]
ub = collisions["UB"][user_input]
e = collisions["e"][user_input]

q = (ma*ua + mb*ub + ma*e*(ua - ub)) / (ma + mb)
p = -e*(ua - ub) + q

print(f"Final Velocity of A: {p} and Final Velocity of B: {q}")

# KE= 1/2(m)(v)**2

initial_ke = 0.5*(ma)*(ua)**2 + 0.5*(mb)*(ub)**2
final_ke = 0.5*(ma)*(p)**2 + 0.5*(mb)*(q)**2

ke_loss = initial_ke - final_ke
print(ke_loss)

collisions["Type"] = collisions["e"].apply(
    lambda x: "Elastic" if x == 1 else "Inelastic")

collisions["q"] = (collisions["MassA"]*collisions["UA"] + collisions["MassB"]*collisions["UB"] + collisions["MassA"]
                   * collisions["e"]*(collisions["UA"] - collisions["UB"])) / (collisions["MassA"] + collisions["MassB"])
collisions["p"] = collisions["e"]*-1 * \
    (collisions["UA"] - collisions["UB"]) + collisions["q"]
collisions["Initial KE"] = 0.5*(collisions["MassA"])*(
    collisions["UA"])**2 + 0.5*(collisions["MassB"])*(collisions["UB"])**2
collisions["Final KE"] = 0.5*(collisions["MassA"])*(collisions["p"])**2 + \
    0.5*(collisions["MassB"])*(collisions["q"])**2
collisions["Energy Loss"] = collisions["Initial KE"] - collisions["Final KE"]


energy_loss_per_type = collisions.groupby("Type")["Energy Loss"].mean()
print(energy_loss_per_type)

plt.scatter(collisions["e"], collisions["Energy Loss"])
plt.xlabel('Coefficient of Restitution (e)', color='#888888', fontsize=11)
plt.ylabel('Energy Loss (Joules)', color='#888888', fontsize=11)
plt.title('Collisions', color='white', fontsize=14, pad=15)


plt.show()
