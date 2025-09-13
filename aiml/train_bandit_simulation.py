
import numpy as np
import pandas as pd
from .reward import compute_reward
from .featurize import featurize_row
from .bandit_policy import ContextualEpsilonGreedy
from .config import ARMS


def generate_users(n=1000):
    plans = ["basic", "standard", "premium"]
    users = []
    for i in range(n):
        users.append({
            "user_id": i,
            "months_subscribed": np.random.poisson(12) + 1,
            "avg_monthly_usage_gb": max(0.1, np.random.normal(50, 20)),
            "sessions_per_month": np.random.poisson(20),
            "last_login_days": int(np.random.exponential(30)),
            "plan_tier": np.random.choice(plans, p=[0.5,0.35,0.15])
        })
    return pd.DataFrame(users)

def run_simulation(num_rounds=10000, epsilon=0.1):
    users = generate_users(n=1000)
    feature_dim = 7
    policy = ContextualEpsilonGreedy(ARMS, feature_dim, epsilon=epsilon)
    
    rewards_list = []
    total_reward = 0.0

    for t in range(num_rounds):
        user = users.sample(1).iloc[0].to_dict()
        x = featurize_row(user)
        arm = policy.select_arm(x)
        reward, retained, new_plan = compute_reward(user, arm)
        policy.update(arm, x, reward)

        total_reward += reward
        rewards_list.append(reward)

        if (t+1) % 1000 == 0:
            print(f"Round {t+1}: avg reward = {total_reward/(t+1):.4f}")

    policy.save("models/bandit")
    print("Simulation complete! Total reward:", total_reward)
    return policy, rewards_list

if __name__ == "__main__":
    policy, rewards_list = run_simulation(num_rounds=10000, epsilon=0.1)

    # plot cumulative average reward
    import matplotlib.pyplot as plt
    cum_avg = np.cumsum(rewards_list)/np.arange(1,len(rewards_list)+1)
    plt.plot(cum_avg)
    plt.title("Cumulative Average Reward")
    plt.xlabel("Round")
    plt.ylabel("Avg Reward")
    plt.show()
