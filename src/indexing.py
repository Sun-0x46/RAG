from pathlib import Path
#import bm25s
import tqdm
from .load_and_split import retrieve_files, load_and_split 
from .tokenizer import tokenize_bm25
from .bm25_indexer import calculate_tf, calculate_df, calculate_doc_len, calculate_idf

#def get_metadata(documents: list[Document]) -> Any:

def index_files(chunk_size, path):
    try:
        retrieved_files = retrieve_files(path)
        documents = load_and_split(retrieved_files, chunk_size)
        tokens = []
        for doc in documents:
            token = tokenize_bm25(doc["text"])
            tokens.append(token)

        #for doc, t in zip(documents, tokens):
        #    print(f"text: {doc["text"]}\ntokens: {t}")
        #    print("=" * 20)

        for chunk in tokens[:3]:
            print(chunk)
            print()
        print("\n================\n")
        tf = calculate_tf(tokens[:3])
        for v in tf:
            print(v)
            print()
        

        df = calculate_df(tokens[:3])
        for k in df:
            print(f"{k}: {df[k]}")


        documents_length, average = calculate_doc_len(tokens)
        

        idf = calculate_idf(df, len(documents_length))
        

    except Exception as e:
        print(f"[errooooooo] {e}")


