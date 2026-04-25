import hashlib

def generate_error_hash(message: str):
    return hashlib.sha256(message.encode()).hexdigest()