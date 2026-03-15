import json
import os


def load_policy():
    current_dir = os.path.dirname(__file__)
    policy_path = os.path.join(current_dir, "policy.json")

    with open(policy_path, "r") as file:
        policy = json.load(file)

    return policy
