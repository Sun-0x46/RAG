from pathlib import Path


def retrieve_files(path) -> list:
    valid_files = {".py", ".md", ".txt", ".json", ".yaml", ".yml", ".rst"}
    skip_dir = {".git", ".github", ".__pycahche__", ".mypy_cache", ".venv"}
    list_of_files = []
    try:
        i = 0
        for item in path.rglob("*"):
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



def split_code(text: str, chunk_size: int) -> list[dict]:
    if chunk_size <= 0:
        raise ValueError("Invalid chunk_size")

    # 1. get the lines, cutting any that are longer than chunk_size
    pieces = []
    for line in text.splitlines(keepends=True):
        for i in range(0, len(line), chunk_size):
            pieces.append(line[i:i + chunk_size])

    # 2. group the pieces into chunks
    documents = []
    current = ""
    start = 0

    for piece in pieces:
        if len(current) + len(piece) > chunk_size:
            end = start + len(current)
            documents.append({"text": current, "start": start, "end": end})
            start = end
            current = ""

        current += piece

    # 3. save the last chunk
    if current:
        documents.append({"text": current, "start": start, "end": start + len(current)})

    return documents


def load_and_split(files: list[Path], chunk_size: int) -> list[dict]:
    if not isinstance(chunk_size, int):
        raise ValueError("Chunk size must be an int")

    if not 0 <= chunk_size <= 2000:
        raise ValueError("Chunk size must be between 0 and 2000")

    documents = []
    for file in files:
        content = load_file(file)
        splitter = split_code if file.suffix == "py" else split_text
        
        #if file.suffix.lower() == ".py":
        #    chunks = split_code(content, chunk_size)
        #else:
        #    flag += 1
        #    continue


        for chunk in splitter(content, chunk_size):
            documents.append({**chunk, "file_path": str(file)})
    

    return documents


