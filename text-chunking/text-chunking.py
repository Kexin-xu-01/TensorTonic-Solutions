import math
def text_chunking(tokens: list, chunk_size: int, overlap: int) -> list:
    """
    Returns fixed-size token chunks with the requested overlap.
    """
    # Write code here
    step_size = chunk_size - overlap
    print("how many steps", len(tokens)/step_size)
    step_num = math.ceil(len(tokens)/step_size)

    chunk = []
    for i in range(step_num):
        start_token = i* step_size
        end_token = start_token + chunk_size
        chunk.append(tokens[start_token:end_token])
        if end_token == len(tokens):
            break

    return chunk
        
    