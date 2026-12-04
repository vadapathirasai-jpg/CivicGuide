import json
import os

chunks_dir = 'backend/data/chunks'
for f in os.listdir(chunks_dir):
    if f.endswith('.json'):
        with open(os.path.join(chunks_dir, f), 'r', encoding='utf-8') as jf:
            data = json.load(jf)
            print(f'\n--- {f} ---')
            for i, chunk in enumerate(data['chunks'][1:4]): # take from middle to ensure we hit sections
                print(f'Chunk {i+1}:')
                print(f'  ID: {chunk["chunk_id"]}')
                print(f'  Type: {chunk["content_type"]}')
                print(f'  Context: {chunk["context"]}')
                print(f'  Pages: {chunk["page_start"]}-{chunk["page_end"]}')
                print(f'  Text preview: {chunk["text"][:150].replace(chr(10), " ")}...')
