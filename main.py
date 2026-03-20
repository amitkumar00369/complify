from fastapi import FastAPI
from routes import ingestion, compliance

app = FastAPI()

app.include_router(ingestion.router)
app.include_router(compliance.router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)