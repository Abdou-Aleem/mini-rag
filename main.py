
from fastapi import FastAPI

app = FastAPI()


def welcome():
    return {
        "message": "Hello mr Body"
    }


@app.get("/welcome")
def welcome_endpoint():
    return welcome()
