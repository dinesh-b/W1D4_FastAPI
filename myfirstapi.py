from fastapi import FastAPI

app = FastAPI(title="Simple FastAPI Example")


@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}


@app.get("/greet/{name}")
def read_item(name: str | None = None):
    return {"Welcome to Social Eagle": name}