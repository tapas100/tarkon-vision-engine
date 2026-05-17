# tarkon-vision-engine

The **Vision Engine** provides all image and document processing capabilities for the Tarkon platform, including homework scanning, OCR, diagram recognition, and whiteboard digitisation.

---

## Responsibilities

- OCR (Optical Character Recognition) on student homework photos
- Handwritten equation recognition and LaTeX conversion
- Diagram and sketch extraction from scanned documents
- PDF page extraction and layout analysis
- Whiteboard frame capture and cleanup (from collaboration sessions)
- Integration with `tarkon-solution-digitization-engine` for parsed answer extraction
- REST API for synchronous and async (job-based) processing

---

## Tech Stack

| Layer          | Technology                               |
|----------------|------------------------------------------|
| Language       | Python 3.12                              |
| Framework      | FastAPI                                  |
| OCR            | Tesseract OCR + pytesseract              |
| Deep Learning  | PaddleOCR (handwriting), Transformers    |
| Equation OCR   | LaTeX-OCR (nougat)                       |
| Image Proc.    | OpenCV, Pillow                           |
| Async Jobs     | Celery + Redis                           |
| Storage        | S3-compatible (MinIO)                    |
| Testing        | pytest                                   |

---

## Project Structure

```
src/
  __init__.py
  api.py
  config.py
  processors/
    __init__.py
    ocr.py               # Tesseract + PaddleOCR
    equation_ocr.py      # LaTeX-OCR
    diagram_extractor.py
    page_layout.py
    whiteboard.py
  pipeline/
    __init__.py
    document_pipeline.py
    homework_pipeline.py
  storage/
    __init__.py
    s3_client.py
    job_store.py
  models/
    __init__.py
    document.py
    ocr_result.py
    job.py
  workers/
    __init__.py
    celery_app.py
    tasks.py
  utils/
    __init__.py
    image_utils.py
tests/
  test_ocr.py
  test_equation_ocr.py
  test_pipeline.py
docs/
Dockerfile
podman-compose.yml
```

---

## API

| Method | Path                      | Description                          |
|--------|---------------------------|--------------------------------------|
| POST   | `/ocr`                    | Extract text from uploaded image     |
| POST   | `/ocr/equation`           | Extract LaTeX from handwritten equation |
| POST   | `/ocr/document`           | Process full document (async)        |
| GET    | `/jobs/{job_id}`          | Get async job status and result      |
| GET    | `/health`                 | Health check                         |

---

## Quick Start

```bash
brew install tesseract
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn src.api:app --reload --port 9010
```

---

## License

MIT
