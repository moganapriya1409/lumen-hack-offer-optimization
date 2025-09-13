

from .reward import compute_reward
from .dummy_users import users

actions = ["no_action", "upgrade", "downgrade", "discount10"]

for user in users:
    print(f"\n--- User {user['user_id']} ---")
    for arm in actions:
        reward, retained, new_plan = compute_reward(user, arm)
        print(f"Action: {arm} | Reward: {reward:.2f} | Retained: {retained} | New Plan: {new_plan}")
