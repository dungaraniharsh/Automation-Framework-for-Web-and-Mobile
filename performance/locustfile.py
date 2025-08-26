from locust import HttpUser, task, between

class IoTUser(HttpUser):
    wait_time = between(1, 3)
    @task(3)
    def view_devices(self):
        self.client.get("/devices")
    @task(1)
    def create_event(self):
        self.client.post("/events", json={"device_id": "dev-1", "value": 42})
