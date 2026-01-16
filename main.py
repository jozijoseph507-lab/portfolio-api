from fastapi import FastAPI

app = FastAPI(title="Portfolio API")

@app.get("/")
def read_root():
    return {"message": "Hello World from Portfolio API"}

@app.get("/projects")
def get_projects():
    return [
        {"name": "JobBoard API", "url": "https://github.com/jozijoseph507-lab/jobboard-api"},
        {"name": "Finance Tracker", "url": "https://github.com/jozijoseph507-lab/finance-tracker"}
    ]
