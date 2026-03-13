from fastapi import FastAPI

app = FastAPI(title="Plailist")

@app.get("/")
async def root():
    return {"status": "running"}