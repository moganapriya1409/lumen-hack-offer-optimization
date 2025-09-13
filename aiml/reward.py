
import numpy as np
from .config import PRICES, UPGRADE_MAP, DOWNGRADE_MAP, DISCOUNT_RATE

def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))

def base_retention_prob(user):
    """
    Estimate base retention probability (before any offer).
    - Longer tenure (months_subscribed) increases retention
    - Higher avg usage increases retention
    - Longer inactivity (last_login_days) decreases retention
    - Premium users get a small boost
    """
    z = (
        0.03 * user.get("months_subscribed", 1)
        + 0.02 * user.get("avg_monthly_usage_gb", 0)
        - 0.03 * user.get("last_login_days", 30)
    )
    if user.get("plan_tier", "").lower() == "premium":
        z += 0.2
    return sigmoid(z)

def action_effect(user, arm):
    """
    Define how each action affects retention probability and revenue.
    """
    plan = user.get("plan_tier", "basic").lower()
    price_now = PRICES[plan]
    new_plan = plan
    new_price = price_now
    delta = 0.0
    cost = 0.0

    if arm == "no_action":
        delta = 0.0

    elif arm == "upgrade":
        new_plan = UPGRADE_MAP[plan]
        new_price = PRICES[new_plan]
        delta = 0.15  # upgrades usually improve retention

    elif arm == "downgrade":
        new_plan = DOWNGRADE_MAP[plan]
        new_price = PRICES[new_plan]
        delta = 0.05  # downgrades may slightly help retention

    elif arm == "discount10":
        new_price = price_now * (1 - DISCOUNT_RATE)
        cost = price_now - new_price
        delta = 0.12  # discounts often improve retention

    return new_plan, new_price, cost, delta

def compute_reward(user, arm):
    """
    Sampled reward = (retention? revenue : 0) - cost
    """
    base_p = base_retention_prob(user)
    new_plan, new_price, cost, delta = action_effect(user, arm)
    new_p = np.clip(base_p + delta, 0, 1)

    retained = np.random.rand() < new_p
    revenue = new_price if retained else 0.0
    reward = revenue - cost
    return reward, retained, new_plan
