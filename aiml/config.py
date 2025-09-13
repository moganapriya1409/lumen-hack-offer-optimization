# Actions the AI can choose
ARMS = ["no_action", "upgrade", "downgrade", "discount10"]

# Monthly plan prices
PRICES = {"basic":5.0, "standard":10.0, "premium":20.0}

# Upgrade / downgrade maps
UPGRADE_MAP = {"basic":"standard", "standard":"premium", "premium":"premium"}
DOWNGRADE_MAP = {"premium":"standard", "standard":"basic", "basic":"basic"}

# Discount cost
DISCOUNT_RATE = 0.10
