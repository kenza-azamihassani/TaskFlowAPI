from fastapi import FastAPI

app = FastAPI(
    title="TaskFlowAPI",
    description="Secure multi-user task management API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Welcome to TaskFlowAPI"}


@app.get("/health")
def health():
    return {"status": "ok"}