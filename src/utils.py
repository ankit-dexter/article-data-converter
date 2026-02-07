import os
import hashlib
from datetime import datetime

def ensure_dir(path):
    os.makedirs(path,exist_ok=True)

def generate_doc_id(dataset, split, idx):
    return f"{dataset}_{split}_{idx:08d}"

def checksum_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def now_utc():
    return datetime.utcnow().isoformat()
