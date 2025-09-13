# save_offer_results.py
import csv
from aiml.offer_optimization import run_offer_optimization

# Example user data (replace this with your teammate's recommended plans later)
user_data = [
    {"plan_tier": "basic", "months_subscribed": 3, "avg_monthly_usage_gb": 5, "last_login_days": 10},
    {"plan_tier": "premium", "months_subscribed": 12, "avg_monthly_usage_gb": 20, "last_login_days": 2},
]

results = []

# Run offer optimization for each user and store result
for user in user_data:
    total_reward = run_offer_optimization([user], rounds=1000)
    results.append({
        "user_plan": user["plan_tier"],
        "reward": total_reward
    })

# Save results to CSV
with open("outputs/offer_results.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["user_plan", "reward"])
    writer.writeheader()
    writer.writerows(results)

print("Offer optimization results saved to outputs/offer_results.csv")
