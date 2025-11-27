from fastapi import FastAPI

app = FastAPI(title="Price & Promotions Engine")


@app.get("/health")
def health_check():
    """Simple health probe for uptime checks."""
    return {"status": "ok"}
