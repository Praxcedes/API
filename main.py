from fastapi import fastapi

app =FastAPI()

@app.get("/healthy_check")
async def ping():
    return {"result": "healthy"}