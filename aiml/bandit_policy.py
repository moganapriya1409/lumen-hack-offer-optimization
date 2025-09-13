import numpy as np
from sklearn.linear_model import SGDRegressor
import joblib
import os

class ContextualEpsilonGreedy:
    def __init__(self, arms, feature_dim, epsilon=0.1, model_dir="models"):
        """
        Contextual epsilon-greedy bandit.
        
        arms: list of possible actions (e.g., ["no_action","upgrade","downgrade","discount10"])
        feature_dim: length of numeric feature vector (from featurize.py)
        epsilon: exploration probability
        model_dir: directory to save/load per-arm models
        """
        self.arms = arms
        self.epsilon = epsilon
        self.feature_dim = feature_dim
        self.model_dir = model_dir
        self.models = {}

        # Initialize one online regressor per arm
        for arm in arms:
            model = SGDRegressor(max_iter=1000, tol=1e-3)
            # warm-start with one dummy example to allow predict before update
            model.partial_fit(np.zeros((1, feature_dim)), [0.0])
            self.models[arm] = model

        os.makedirs(model_dir, exist_ok=True)

    def predict_expected(self, x):
        """
        Predict expected reward for each arm given user features x.
        x: 1D numpy array of length feature_dim
        Returns: dict {arm: expected_reward}
        """
        X = x.reshape(1, -1)
        preds = {arm: float(self.models[arm].predict(X)[0]) for arm in self.arms}
        return preds

    def select_arm(self, x):
        """
        Select an arm using epsilon-greedy strategy.
        With probability epsilon, pick a random arm (exploration).
        Otherwise, pick arm with highest predicted reward (exploitation).
        """
        if np.random.rand() < self.epsilon:
            return np.random.choice(self.arms)
        preds = self.predict_expected(x)
        return max(preds.items(), key=lambda kv: kv[1])[0]

    def update(self, arm, x, reward):
        """
        Update the model of the chosen arm with observed reward.
        arm: string, the action taken
        x: 1D numpy array, user features
        reward: float, observed reward
        """
        X = x.reshape(1, -1)
        y = np.array([reward])
        self.models[arm].partial_fit(X, y)

    def save(self, path_prefix="models/bandit"):
        """
        Save each arm's model to a file.
        """
        for arm, model in self.models.items():
            joblib.dump(model, f"{path_prefix}_{arm}.joblib")

    def load(self, path_prefix="models/bandit"):
        """
        Load saved models for each arm.
        """
        for arm in self.arms:
            self.models[arm] = joblib.load(f"{path_prefix}_{arm}.joblib")
