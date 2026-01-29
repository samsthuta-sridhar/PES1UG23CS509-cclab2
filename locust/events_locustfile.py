from locust import HttpUser, task, between

class EventsUser(HttpUser):
    wait_time = between(0.5, 1.5)  # tighter distribution = higher throughput

    def on_start(self):
        # Common headers reused across requests
        self.headers = {
            "Accept": "application/json",
            "User-Agent": "locust"
        }

    @task
    def view_events(self):
        with self.client.get(
            "/events",
            params={"user": "locust_user"},
            headers=self.headers,
            name="/events",
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure(f"Unexpected status: {response.status_code}")
