from fastapi import FastAPI, UploadFile, File
from pydantic import BaseModel
from pathlib import Path

from rag_pipeline import ask_question

app = FastAPI()


# BASE_DIR = Path(__file__).resolve().parent
# UPLOAD_DIR = BASE_DIR / "uploaded_pdfs"
# UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

PDF_CONTENT = None 

class Question(BaseModel):
    query: str


@app.get("/")
def root():
    return {"status": "Hello Mask"}


@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):

    global PDF_CONTENT

    if file.content_type != "application/pdf":
        return {"error": "Please upload a PDF file only."}

    # save_path = UPLOAD_DIR / "latest.pdf"

    # with open(save_path, "wb") as f:
    #     f.write(await file.read())
    PDF_CONTENT = await file.read()
    return {"message": "PDF uploaded successfully"}
    

@app.post("/ask")
def ask(q: Question):

    global PDF_CONTENT

    # pdf_path = UPLOAD_DIR / "latest.pdf"


    # if not pdf_path.exists():
    #     return {"error": "No PDF uploaded yet."}

    if PDF_CONTENT is None:
        return {"error": "No PDF uploaded yet."}


    # answer = ask_question(q.query, str(pdf_path))
    answer = ask_question(q.query, PDF_CONTENT)

    return {"answer": answer}