import hashlib

def hash_password(password: str) -> str:
    hash_object = hashlib.sha256(password.encode('utf-8'))
    
    return hash_object.hexdigest()

def verify_password(stored_hash: str, provided_password: str) -> bool:
    return hash_password(provided_password) == stored_hash
