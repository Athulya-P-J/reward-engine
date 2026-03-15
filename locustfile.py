from locust import HttpUser, task, between


class RewardUser(HttpUser):

    wait_time = between(1, 3)

    @task
    def decide_reward(self):
        payload = {
            "txn_id": "TXN1001",
            "user_id": "USER001",
            "merchant_id": "MERCHANT01",
            "amount": 200,
            "txn_type": "PURCHASE",
            "ts": "2026-03-15T10:00:00Z"
        }

        self.client.post("/v1/reward/decide", json=payload)