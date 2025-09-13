# run_optimization.py
from aiml.offer_optimization import run_offer_optimization

# Example user data (dummy or exported from teammate’s recommendations)
user_data = [
    {"plan_tier": "basic", "months_subscribed": 3, "avg_monthly_usage_gb": 5, "last_login_days": 10},
    {"plan_tier": "premium", "months_subscribed": 12, "avg_monthly_usage_gb": 20, "last_login_days": 2},
]

# Run optimization
total_reward = run_offer_optimization(user_data, rounds=5000)
print("Total reward from simulation:", total_reward)
