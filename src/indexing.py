from pathlib import Path
import tqdm
from .load_and_split import retrieve_files, load_and_split 
from .tokenizer import tokenize_bm25
from .bm25_indexer import (
        calculate_tf,
        calculate_df,
        calculate_doc_len,
        calculate_idf,
        save_index
    )

#def get_metadata(documents: list[Document]) -> Any:

def index_files(chunk_size, path):
    try:
        retrieved_files = retrieve_files(path)
        documents = load_and_split(retrieved_files, chunk_size)

        tokens = []
        for doc in documents:
            token = tokenize_bm25(doc["text"])
            tokens.append(token)

        tf = calculate_tf(tokens)
        df = calculate_df(tokens)
        documents_length, average = calculate_doc_len(tokens)
        idf = calculate_idf(df, len(documents_length))
        save_index({
            "documents": documents,
            "tokens": tokens,
            "tf": tf,
            "df": df,
            "documents_length": documents_length,
            "average": average,
            "idf": idf
        })
        

    except Exception as e:
        print(f"[errooooooo] {e}")


