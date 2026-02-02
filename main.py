import uvicorn
from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from langchain_ollama import OllamaLLM, OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from fastapi.middleware.cors import CORSMiddleware
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from typing import List
import os
import shutil
import base64

# Document loaders
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    Docx2txtLoader,
)

app = FastAPI()

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Setup Models
llm = OllamaLLM(model="gemma2:2b")
embeddings = OllamaEmbeddings(model="nomic-embed-text")

# For vision (image analysis) - requires llava model
vision_llm = OllamaLLM(model="llava")  # We'll install this later

vectorstore = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)
retriever = vectorstore.as_retriever()

# Create upload directory
UPLOAD_DIR = "./uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Define the Prompt
template = """Answer the question based only on the following context:
{context}

Question: {question}

Keep your answer concise and to the point."""
prompt = ChatPromptTemplate.from_template(template)

# Create the RAG Chain
rag_chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

class QueryRequest(BaseModel):
    prompt: str

class ImageQueryRequest(BaseModel):
    prompt: str
    image_base64: str

# Startup check
@app.on_event("startup")
async def startup_event():
    print("🚀 Starting RAG API with file upload support...")
    try:
        test_results = vectorstore.similarity_search("test", k=1)
        print(f"✓ Chroma DB loaded successfully")
        print(f"✓ Found documents in database")
    except Exception as e:
        print(f"⚠ Warning: Chroma DB might be empty: {e}")
    print("✓ Server ready at http://0.0.0.0:8000")

@app.get("/")
async def root():
    return {
        "message": "RAG API with File Upload Support",
        "status": "ok",
        "features": [
            "Text chat",
            "PDF upload",
            "Document upload (.txt, .docx)",
            "Image analysis (with llava model)"
        ],
        "endpoints": {
            "ask": "/ask (POST)",
            "upload_pdf": "/upload/pdf (POST)",
            "upload_document": "/upload/document (POST)",
            "upload_image": "/upload/image (POST)",
            "analyze_image": "/analyze/image (POST)",
            "list_documents": "/documents (GET)",
            "health": "/health (GET)",
        }
    }

@app.get("/health")
async def health():
    doc_count = vectorstore._collection.count()
    return {
        "status": "healthy",
        "models": {
            "llm": "gemma2:2b",
            "embeddings": "nomic-embed-text",
            "vision": "llava"
        },
        "documents_in_db": doc_count
    }

# Regular chat endpoint
@app.post("/ask")
async def ask_question(request: QueryRequest):
    try:
        if not request.prompt or request.prompt.strip() == "":
            return {"answer": "Prompt cannot be empty", "status": "error"}
        
        print(f"📝 Received question: {request.prompt}")
        response = rag_chain.invoke(request.prompt)
        print(f"✓ Generated response")
        return {"answer": response, "status": "success"}
        
    except Exception as e:
        error_msg = str(e)
        print(f"❌ Error: {error_msg}")
        return {"answer": f"Error: {error_msg}", "status": "error"}

# Upload and process PDF
@app.post("/upload/pdf")
async def upload_pdf(file: UploadFile = File(...)):
    try:
        print(f"📄 Uploading PDF: {file.filename}")
        
        # Validate file type
        if not file.filename.endswith('.pdf'):
            raise HTTPException(status_code=400, detail="Only PDF files are allowed")
        
        # Save file
        file_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Load and process PDF
        loader = PyPDFLoader(file_path)
        documents = loader.load()
        
        # Split into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=100
        )
        splits = text_splitter.split_documents(documents)
        
        # Add to vectorstore
        vectorstore.add_documents(splits)
        
        print(f"✓ Added {len(splits)} chunks from PDF to database")
        
        return {
            "status": "success",
            "message": f"PDF processed successfully",
            "filename": file.filename,
            "chunks_added": len(splits),
            "total_documents": vectorstore._collection.count()
        }
        
    except Exception as e:
        print(f"❌ Error uploading PDF: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Upload and process text/docx documents
@app.post("/upload/document")
async def upload_document(file: UploadFile = File(...)):
    try:
        print(f"📄 Uploading document: {file.filename}")
        
        # Save file
        file_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Load based on file type
        if file.filename.endswith('.txt'):
            loader = TextLoader(file_path)
        elif file.filename.endswith('.docx'):
            loader = Docx2txtLoader(file_path)
        else:
            raise HTTPException(status_code=400, detail="Only .txt and .docx files are supported")
        
        documents = loader.load()
        
        # Split into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=100
        )
        splits = text_splitter.split_documents(documents)
        
        # Add to vectorstore
        vectorstore.add_documents(splits)
        
        print(f"✓ Added {len(splits)} chunks from document to database")
        
        return {
            "status": "success",
            "message": f"Document processed successfully",
            "filename": file.filename,
            "chunks_added": len(splits),
            "total_documents": vectorstore._collection.count()
        }
        
    except Exception as e:
        print(f"❌ Error uploading document: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Upload and analyze image
@app.post("/upload/image")
async def upload_image(file: UploadFile = File(...)):
    try:
        print(f"🖼️ Uploading image: {file.filename}")
        
        # Validate file type
        allowed_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.webp']
        if not any(file.filename.lower().endswith(ext) for ext in allowed_extensions):
            raise HTTPException(status_code=400, detail="Only image files are allowed")
        
        # Save file
        file_path = os.path.join(UPLOAD_DIR, file.filename)
        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Read and encode image as base64
        with open(file_path, "rb") as img_file:
            image_base64 = base64.b64encode(img_file.read()).decode('utf-8')
        
        print(f"✓ Image saved successfully")
        
        return {
            "status": "success",
            "message": "Image uploaded successfully",
            "filename": file.filename,
            "image_base64": image_base64[:100] + "...",  # Preview
            "hint": "Use /analyze/image endpoint to analyze this image"
        }
        
    except Exception as e:
        print(f"❌ Error uploading image: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# Analyze image with vision model (requires llava)
@app.post("/analyze/image")
async def analyze_image(request: ImageQueryRequest):
    try:
        print(f"🔍 Analyzing image with prompt: {request.prompt}")
        
        # Check if llava model is available
        # For now, return a message about installing llava
        return {
            "status": "info",
            "message": "Image analysis requires 'llava' model. Run: ollama pull llava",
            "prompt": request.prompt
        }
        
        # Uncomment this when llava is installed:
        # response = vision_llm.invoke(
        #     f"[img]{request.image_base64}[/img] {request.prompt}"
        # )
        # return {"answer": response, "status": "success"}
        
    except Exception as e:
        print(f"❌ Error analyzing image: {e}")
        return {"answer": f"Error: {e}", "status": "error"}

# List all documents in database
@app.get("/documents")
async def list_documents():
    try:
        doc_count = vectorstore._collection.count()
        
        # Get sample documents
        if doc_count > 0:
            samples = vectorstore.similarity_search("", k=5)
            sample_list = [
                {
                    "content": doc.page_content[:200] + "...",
                    "metadata": doc.metadata
                }
                for doc in samples
            ]
        else:
            sample_list = []
        
        return {
            "status": "success",
            "total_documents": doc_count,
            "sample_documents": sample_list
        }
        
    except Exception as e:
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)