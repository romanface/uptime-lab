from fastapi import FastAPI


app = FastAPI(
    title="Uptime Lab API",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "service": "uptime-lab",
        "message": "API is running",
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
    }
