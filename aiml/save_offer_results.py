# aiml/save_offer_results.py

import csv
from .reward import compute_reward
from .dummy_users import users

actions = ["no_action", "upgrade", "downgrade", "discount10"]

# CSV file path
output_file = "outputs/offer_results.csv"

# Open CSV file for writing
with open(output_file, mode="w", newline="") as file:
    writer = csv.writer(file)
    # Header
    writer.writerow(["user_id", "action", "reward", "retained", "new_plan"])

    # Compute rewards for each user and action
    for user in users:
        for arm in actions:
            reward, retained, new_plan = compute_reward(user, arm)
            writer.writerow([user["user_id"], arm, round(reward, 2), retained, new_plan])

print(f"Offer optimization results saved to {output_file}")
