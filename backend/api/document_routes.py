
from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
from backend.rag.dataprocessor import run

router = APIRouter()

PDF_DIR = Path("resources/pdf")
PDF_DIR.mkdir(parents=True, exist_ok=True)


@router.post("/documents/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    pdf_path = PDF_DIR / "current.pdf"

    try:
        content = await file.read()

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded PDF is empty"
            )

        pdf_path.write_bytes(content)

        result = run(str(pdf_path))

        return {
            "filename": file.filename,
            "status": "success",
            "result": result
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"PDF processing failed: {str(e)}"
        )

    finally:
        await file.close()
