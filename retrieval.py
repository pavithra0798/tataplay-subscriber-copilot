def chunk_text(text,size=400,overlap=60):
    """Split into overlapping character chunks without redundant tail."""
    if not 0<=overlap<size: raise ValueError('Invalid overlap')
    return [text[i:i+size] for i in range(0,max(0,len(text)-overlap),size-overlap)]
