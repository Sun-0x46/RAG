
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
        return 0.0

    average_doc_len = sum(document_len) / len(document_len)

    return document_len, average_doc_len


def calculate_idf(doc_freq, docs_total):
    idf = {}

    for term, df in doc_freq.items():
        idf[term] = math.log(
            1 + (docs_total - df + 0.5) / (df + 0.5)

        )
    
    return idf








