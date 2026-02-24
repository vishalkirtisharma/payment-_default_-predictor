from fastapi import FastAPI
from router import ML

app = FastAPI()


@app.get('/')
def home():
    return 'Hello World'

for route in [ML]:
    app.include_router(route.router)