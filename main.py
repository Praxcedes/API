from fastapi import FastAPI

app = FastAPI()

@app.get("/healthy_check")
async def ping():
    return {"result": "healthy"}
