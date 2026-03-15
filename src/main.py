from fastapi import FastAPI

app = FastAPI(
    title="pythonasia2026",
    description="pythonasia2026",
)


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "healthy"}
