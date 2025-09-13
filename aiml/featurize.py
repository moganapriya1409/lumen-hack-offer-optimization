import numpy as np

def featurize_row(user: dict) -> np.ndarray:
    """
    Converts a user dictionary into a numeric vector for the bandit.
    
    Input example:
    {
        "months_subscribed": 12,
        "avg_monthly_usage_gb": 50,
        "sessions_per_month": 20,
        "last_login_days": 5,
        "plan_tier": "basic"
    }

    Output:
    np.array([months_subscribed, avg_monthly_usage_gb, sessions_per_month, last_login_days, plan_basic, plan_standard, plan_premium])
    """
    months_subscribed = user.get("months_subscribed", 0)
    avg_monthly_usage_gb = user.get("avg_monthly_usage_gb", 0)
    sessions_per_month = user.get("sessions_per_month", 0)
    last_login_days = user.get("last_login_days", 0)

    plan_tier = user.get("plan_tier", "basic").lower()
    plan_basic = 1 if plan_tier == "basic" else 0
    plan_standard = 1 if plan_tier == "standard" else 0
    plan_premium = 1 if plan_tier == "premium" else 0

    features = np.array([
        months_subscribed,
        avg_monthly_usage_gb,
        sessions_per_month,
        last_login_days,
        plan_basic,
        plan_standard,
        plan_premium
    ], dtype=float)

    return features
