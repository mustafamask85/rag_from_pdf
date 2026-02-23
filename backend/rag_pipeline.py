from pypdf import PdfReader
import re
from sentence_transformers import SentenceTransformer, util
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from io import BytesIO


# if we want to save in disk
# def read_pdf(path):
#     reader = PdfReader(path)
#     full_text = ""
#     for page in reader.pages:
#         full_text += (page.extract_text() or "") + "\n"
#     return full_text

# if we want to save in ram
def read_pdf_from_bytes(file_bytes):
    reader = PdfReader(BytesIO(file_bytes))
    full_text = ""
    for page in reader.pages:
        full_text += (page.extract_text() or "") + "\n"
    return full_text


def clean_text(text):
    text = re.sub(r'\n+', '\n', text)  
    text = re.sub(r'\s+', ' ', text)   
    text = text.strip()
    return text

# def chunk_text(text, max_chars=800):
#     chunks = []
#     for i in range(0, len(text), max_chars):
#         chunk = text[i:i + max_chars]
#         if len(chunk.strip()) > 20:
#             chunks.append(chunk.strip())
#     return chunks

# def ask_question(question, pdf_path="uploaded_pdfs/latest.pdf"):

def ask_question(question,file_bytes):

   
    #text = read_pdf(pdf_path)
    text =  read_pdf_from_bytes(file_bytes)
    cleaned_text = clean_text(text)
    chunks = [line.strip() for line in cleaned_text.split("\n") if line.strip()]

    
    embed_model = SentenceTransformer("intfloat/multilingual-e5-base")
    chunk_embeddings = embed_model.encode(chunks, convert_to_tensor=True)

    question_embedding = embed_model.encode(question, convert_to_tensor=True)
    scores = util.cos_sim(question_embedding, chunk_embeddings)[0]
    best_idx = scores.argmax()
    context = chunks[best_idx]

    
    prompt = f"""
    Answer using only the information below.
    If the answer is not found, say: I don't know.

    Context:
    {context}

    Question:
    {question}
    """

    tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
    model = AutoModelForSeq2SeqLM.from_pretrained("google/flan-t5-base")

    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(**inputs, max_new_tokens=50)
    answer = tokenizer.decode(outputs[0], skip_special_tokens=True)

    return answer


# just for test it 
# full_text = read_pdf("backend\Mustafa-Ali2025.pdf")
# print(full_text)
# print("#"*50)
# cleaned_text = clean_text(full_text)
# print(cleaned_text)
# print("#"*50)
# chunks = [line.strip() for line in cleaned_text.split("\n") if line.strip()]
# print(chunks)
# print("#"*50)
# print(len(chunks))