from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

# Initialize embeddings and vectorstore
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vectorstore = Chroma(persist_directory="./chroma_db", embedding_function=embeddings)

# Get the collection
collection = vectorstore._collection

# Check document count
doc_count = collection.count()
print(f"📊 Total documents in Chroma DB: {doc_count}")

if doc_count > 0:
    # Get a sample document
    results = vectorstore.similarity_search("test", k=1)
    if results:
        print(f"\n📄 Sample document:")
        print(f"Content: {results[0].page_content[:200]}...")
        print(f"Metadata: {results[0].metadata}")
else:
    print("\n⚠️  WARNING: Your Chroma DB is EMPTY!")
    print("You need to add documents before the RAG can work.")
    print("\nTo add documents, you need to:")
    print("1. Create a script to load your documents")
    print("2. Chunk them into smaller pieces")
    print("3. Add them to the vectorstore")