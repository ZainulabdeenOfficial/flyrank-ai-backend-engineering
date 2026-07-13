from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Hello FlyRank"
    }

@app.get("/name")
def get_name():
    return {
        "name": "M Zain Ul Abideen"
    }