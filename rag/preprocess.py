import re

def preprocess_text(text, max_chunk_size=500):
    # Remove common web junk
    junk_patterns = [
        r'Conditions of Use',
        r'Privacy Policy',
        r'©.*Amazon',
        r'All rights reserved',
        r'Filter Filters',
        r'Showing results.*',
    ]
    for pattern in junk_patterns:
        text = re.sub(pattern, '', text, flags=re.IGNORECASE)

    text = re.sub(r'\s+', ' ', text)

    sentences = re.split(r'(?<=[.!?]) +', text)

    chunks, chunk = [], ""
    for s in sentences:
        if len(chunk) + len(s) < max_chunk_size:
            chunk += s + " "
        else:
            chunks.append(chunk.strip())
            chunk = s + " "
    if chunk:
        chunks.append(chunk.strip())

    return chunks

