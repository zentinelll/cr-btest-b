import hashlib

def fingerprint(data: bytes) -> str:
    """Return a sha256 fingerprint of the input."""
    return hashlib.sha256(data).hexdigest()
