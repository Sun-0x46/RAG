import json
from pathlib import Path
from .tokenizer import tokenize_bm25
from .bm25_indexer import load_index, calculate_bm25

def retrieve_chunks_cached(query: str, k: int, index_path: str):
    indexer = load_index(index_path)
    query_tokens = tokenize_bm25(query)
    
    scores = calculate_bm25(query_tokens, indexer)
    documents = indexer["documents"]

    #if len(scores) != len(documents):
    #    raise ValueError()
    
    results = []
    for doc_id, score in enumerate(scores):
        if score < 0:
            continue

        results.append({
            **documents[doc_id],
            "score": score
        })

    results.sort(key=lambda document: document["score"], reverse=True)

    return results[:k]

def retrieve_chunks(query: str, k: int = 5):
    if not isinstance(query, str):
        raise ValueError("query must be a string")

    if not isinstance(k, int):
        raise ValueError("K must be an int")
    
    try:
        if not query.strip() or k <= 0:
            return []
    except (AttributeError, TypeError) as e:
        raise ValueError("query must be a string and 'k' an int")

    results = retrieve_chunks_cached(
        query.strip(),
        k,
        str("data/processed/bm25_index/json"),
    )

    return results
