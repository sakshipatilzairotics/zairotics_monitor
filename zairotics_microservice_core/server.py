from fastapi import FastAPI

class MicroServiceCore:

    def __init__(self):
        self.app = FastAPI()

    def get_app(self):
        return self.app