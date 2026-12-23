from pathlib import Path


def retrieve_files(path) -> list:
    valid_files = {".py", ".md", ".txt", ".json", ".yaml", ".yml", ".rst"}
    skip_dir = {".git", ".github", ".__pycahche__", ".mypy_cache", ".venv"}
    list_of_files = []
    try:
        i = 0
        for item in path.rglob("*"):
            if item.name == "find_cuda_init.py":
                print(f"-----------___>>>>   {item} == {i}")
            if (
                item.is_file()
                and item.suffix.lower() in valid_files
                and not any(skip in item.parts for skip in skip_dir)
            ):
                list_of_files.append(item)
                i += 1
    except OSError as e:
        raise ValueError(f"Could not scan folder '{path} : {e}")

    return list_of_files




def load_file(file:Path) -> str:
    try:    
        with open(file, "r", encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        raise ValueError(f"Could not read a file: {e}")




def split_text(text: str, chunk_size: int, overlap: int = 50) -> list:
    if chunk_size <= 0 or overlap < 0 or chunk_size <= overlap:
        raise ValueError("Invalid chunk_size or overlap")

    documents = []
    separators = ["\n\n", "\n", " "]
    start = 0

    while start < len(text):
        end = min(start + chunk_size, len(text))

        # 1. choose where the chunk ends
        if end < len(text):
            lowest = start + max(overlap + 1, chunk_size // 2)
            for sep in separators:
                position = text.rfind(sep, lowest, end)
                if position != -1:
                    end = position + len(sep)
                    break

        documents.append({"text": text[start:end], "start": start, "end": end})

        if end == len(text):
            break

        # 2. choose where the next chunk starts
        next_start = max(start + 1, end - overlap)

        if text[end - 1] in " \n":  # the chunk did not cut a word
            overlap_start = next_start
            next_start = end  # no overlap, unless a clean spot is found below
            for sep in separators:
                position = text.find(sep, overlap_start, end - 1)
                if position != -1:
                    next_start = position + len(sep)
                    break

        start = next_start

    return documents



def split_recursive(text: str, separators: list, chunk_size: int) -> list:
    if len(text) <= chunk_size:
        return [text]

    if not separators:  # nothing left to split on: cut by length
        return [text[i:i + chunk_size] for i in range(0, len(text), chunk_size)]

    separator = separators[0]
    chunks = []
    current = ""

    for i, part in enumerate(text.split(separator)):
        if i > 0:
            part = separator + part

        if len(current) + len(part) <= chunk_size:
            current += part
        else:
            chunks.append(current)
            current = ""

            if len(part) > chunk_size:
                chunks.extend(split_recursive(part, separators[1:], chunk_size))
            else:
                current = part

    chunks.append(current)
    return chunks


def split_code(text: str, chunk_size: int) -> list:
    if chunk_size <= 0:
        raise ValueError("Invalid chunk_size")

    separators = ["\nclass ", "\ndef ", "\n\tdef ", "\n\n", "\n", " "]
    chunks = split_recursive(text, separators, chunk_size)

    return [chunk.strip() for chunk in chunks if chunk.strip()]


def load_and_split(files: list[Path], chunk_size: int) -> list[dict]:
    if not isinstance(chunk_size, int):
        raise ValueError("Chunk size must be an int")

    if not 0 <= chunk_size <= 2000:
        raise ValueError("Chunk size must be between 0 and 2000")

    print(files)
    documents = []
    flag = 0  
    content = load_file(files)
    
    #chunks = split_text(content, chunk_size)

    chunks = split_code(content, chunk_size, 10)
    print(len(chunks))


        #if file.suffix == ".py" and flag == 1:
        #    chunks = split_code(content, chunk_size)
        #else:
        #chunks = split_text(content, chunk_size)
        #
        #for chunk in chunks:
        #    documents.append({
        #        "text": chunk["text"],
        #        "start": chunk["start"],
        #        "end": chunk["end"]
        #    })
    

    return documents 





