from fastapi import FastAPI

from src import db_router

app = FastAPI()
app.include_router(db_router)

@app.get("/is_healthy")
def health_check():
    return {"status": "OK"}
