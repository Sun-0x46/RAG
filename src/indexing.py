from pathlib import Path
#import bm25s
import tqdm
from .load_and_split import retrieve_files, load_and_split 


#def get_metadata(documents: list[Document]) -> Any:
#    content: list[str] = []
#    metadata: list[dict] = []
#
#    for doc in tqdm.tqdm(documents, desc="MB25S INDEXING"):
#        content.append(doc.page_content)
#        metadata.append(
#            {
#                "file_path": doc.metadata["source"],
#                "start": doc.metadata["start_index"],
#                "end": doc.metadata["start_index"] + len(doc.page_content),
#            }
#        )
#    return content, metadata



def index_files(chunk_size, path):
    try:
        retrieved_files = retrieve_files(path)
        documents = load_and_split(retrieved_files, chunk_size)
        print(len(documents))

        #print("=========================code split========================\n\n")
        #documents = load_and_split(retrieved_files[2], chunk_size)

        #print()
        #for k in documents[2]:
        #    if k == "text":
        #        print(f"{k}:\n'{documents[2][k]}'")
        #    else:
        #        print(f"{k}:\n{documents[2][k]}")

    except Exception as e:
        print(f"[errooooooo] {e}")


