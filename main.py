from uvicorn import run
from fastapi import FastAPI
from routes import route


app = FastAPI()

app.include_router(route)

if __name__ == "__main__":
    run(app, host="0.0.0.0", port=8000, workers=1)
