import math
import json
from pathlib import Path


path = Path("data/processed/bm25_index.json")

def save_index(doc_index: dict):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(doc_index, f, indent=4, ensure_ascii=False)

def load_index(file: str):
    try:
        with path.open("r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        raise ValueError(f"Couldnt load the index file: {e}")


def calculate_tf(doc_tokens):
    term_frequencies = []

    for tokens in doc_tokens:
        tf = {}

        for token in tokens:
            if token in tf:
                tf[token] += 1

            else:
                tf[token] = 1

        term_frequencies.append(tf)

    return term_frequencies



def calculate_df(doc_tokens):
    document_frequencies = {}

    for tokens in doc_tokens:
        seen_in_document = set(tokens)

        for token in seen_in_document:
            if token in document_frequencies:
                document_frequencies[token] += 1
            else:
                document_frequencies[token] = 1
    
    return document_frequencies


def calculate_doc_len(doc_tokens):
    document_len = []

    for tokens in doc_tokens:
        document_len.append(len(tokens))

    if not document_len:
        return [], 0.0

    average_doc_len = sum(document_len) / len(document_len)

    return document_len, average_doc_len


def calculate_idf(doc_freq, docs_total):
    idf = {}

    for term, df in doc_freq.items():
        idf[term] = math.log(
            1 + (docs_total - df + 0.5) / (df + 0.5)

        )
    
    return idf



def calculate_bm25(query_tokens: list[str], index: dict) -> list[float]:
    k1 = 1.5 
    b = 0.75 

    tf = index["tf"]
    df = index["df"]
    idf = index["idf"]
    doc_len = index["documents_length"]
    average = index["average"]

    scores = []

    for doc_id, doc_tf in enumerate(tf):
        score = 0.0 
        
        for token in set(query_tokens):
            frequency = doc_tf.get(token, 0)

            if frequency == 0:
                continue

            term_idf = idf.get(token, 0)
            doc_length = doc_len[doc_id]

            length_normalization = (
                1 - b + b * (doc_length / average)
            )

            term_tf = (
                frequency * (k1  + 1) / (frequency + k1 * length_normalization)
            )

            score += term_idf * term_tf
        
        scores.append(score)

    return scores




