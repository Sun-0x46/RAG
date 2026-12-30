from .tokenizer import tokenize_bm25
from .bm25_indexer import load_index, calculate_bm25


def retrieve_chunks(query: str, k: int = 5) -> list[dict]:
    # 1. Validate inputs
    if not isinstance(query, str):
        raise ValueError("Query must be a string")

    if not isinstance(k, int) or isinstance(k, bool):
        raise ValueError("k must be an integer")

    if not query.strip():
        raise ValueError("Query cannot be empty")

    if k <= 0:
        raise ValueError("k must be greater than 0")

    # 2. Load the BM25 index
    index = load_index("data/processed/bm25_index.json")
    query_tokens = tokenize_bm25(query.strip())

    if not query_tokens:
        return []

    # 4. Calculate BM25 scores
    scores = calculate_bm25(query_tokens, index)

    documents = index["documents"]

    if len(scores) != len(documents):
        raise ValueError("Scores and documents have different lengths")

    # 5. Associate each score with its original document
    results = []

    for doc_id, score in enumerate(scores):
        if score <= 0:
            continue

        results.append({
            **documents[doc_id],
            "score": score
        })

    # 6. Sort by score, highest first
    results.sort(
        key=lambda document: document["score"],
        reverse=True
    )

    # 7. Return the top k chunks
    return results[:k]



