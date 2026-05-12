from locust import HttpUser, task, between

class MasAppsPerformanceUser(HttpUser):
    wait_time = between(1, 3)

    @task
    def view_index(self):
        self.client.get("/")

    @task
    def view_video_gallery(self):
        self.client.get("/video-gallery")

    def on_start(self):
        pass
