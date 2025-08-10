import os
import chromadb
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma
import datetime

embedding = OpenAIEmbeddings()
vector_db_path = "./vectorstore"

def store_vectors(log_chunks):
    if not os.path.exists(vector_db_path):
        os.makedirs(vector_db_path)
    db = Chroma(collection_name="log_vectors", embedding_function=embedding, persist_directory=vector_db_path)
    for chunk in log_chunks:
        texts = [log['raw'] for log in chunk]
        metadatas = [{"timestamp": str(log['timestamp'])} for log in chunk]
        db.add_texts(texts, metadatas)
    db.persist()

def clear_old_vectors(window_days=90):
    db = Chroma(collection_name="log_vectors", embedding_function=embedding, persist_directory=vector_db_path)
    all_docs = db.get(include=['metadatas'])
    ids_to_delete = [i for i, meta in enumerate(all_docs['metadatas']) if
                     (datetime.datetime.now() - datetime.datetime.fromisoformat(meta['timestamp'])).days > window_days]
    db.delete(ids=ids_to_delete)
    db.persist()
