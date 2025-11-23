from fastapi import FastAPI
from fastapi.responses import PlainTextResponse, FileResponse
from fastapi.staticfiles import StaticFiles

# Import your agents using the new app folder structure
from TourismFriend.models.schema import UserInput
from TourismFriend.agents.Parent import tourism_agent

app = FastAPI()

# Serve frontend static files
app.mount("/frontend", StaticFiles(directory="TourismFriend/frontend"), name="frontend")
app.mount("/static", StaticFiles(directory="TourismFriend/frontend"), name="static")

# Root route serving index.html
@app.get("/")
def home():
    return FileResponse("TourismFriend/frontend/index.html")

# POST endpoint for tourism queries
@app.post("/tourism", response_class=PlainTextResponse)
def run_agent(data: UserInput):
    return tourism_agent(data.query)
