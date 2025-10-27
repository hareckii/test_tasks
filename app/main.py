from fastapi import FastAPI

from src import org_router

app = FastAPI()
app.include_router(org_router)

@app.get("/is_healthy")
def health_check():
    return {"status": "OK"}
