from fastapi import FastAPI
from zairotics_microservice_core import MicroServiceCore

service = MicroServiceCore()
app = service.get_app()


@app.get("/hello")
def hello():
    return {"message": "Hello from FastAPI"}

@app.get("/")
def home():
    return {"message": "Zairotics Microservice Running"}

@app.get("/status")
def status():
    return {"status": "Healthy"}

