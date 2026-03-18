import secrets
import hashlib
import time


class TokenManager:

    def __init__(self, expiry_seconds=60):
        self.expiry_seconds = expiry_seconds
        self.tokens = {}

    def generate_token(self, user_id):
        raw_token = secrets.token_hex(16)
        token_hash = hashlib.sha256(raw_token.encode()).hexdigest()

        self.tokens[token_hash] = {
            "user_id": user_id,
            "created_at": time.time()
        }

        return raw_token

    def validate_token(self, token):
        token_hash = hashlib.sha256(token.encode()).hexdigest()

        if token_hash not in self.tokens:
            return False

        token_data = self.tokens[token_hash]
        current_time = time.time()

        if current_time - token_data["created_at"] > self.expiry_seconds:
            return False

        return True