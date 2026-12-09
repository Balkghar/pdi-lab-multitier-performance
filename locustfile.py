from random import choice

from locust import HttpUser, constant, task

COUNTRIES = ("switzerland", "france", "germany", "italy", "spain")


class ApiUser(HttpUser):
    host = "http://localhost:8080"
    wait_time = constant(1)

    @task
    def get_airquality(self):
        self.client.get(
            "/airquality",
            params={"country": choice(COUNTRIES)},
            name="/airquality",
        )

