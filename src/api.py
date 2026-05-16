from fastapi import FastAPI, UploadFile

app = FastAPI(title="Tarkon Vision Engine", version="0.1.0")


@app.get("/health")
async def health() -> dict:
    return {"status": "ok", "service": "tarkon-vision-engine"}


@app.post("/ocr")
async def ocr(file: UploadFile) -> dict:
    raise NotImplementedError("Vision engine not yet implemented")


@app.post("/ocr/equation")
async def ocr_equation(file: UploadFile) -> dict:
    raise NotImplementedError("Vision engine not yet implemented")
