import time


class RateLimiter:

    def __init__(self, max_requests=5, window_seconds=60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = {}

    def is_allowed(self, user_id):
        current_time = time.time()

        if user_id not in self.requests:
            self.requests[user_id] = []

        # Remove old requests outside time window
        self.requests[user_id] = [
            t for t in self.requests[user_id]
            if current_time - t < self.window_seconds
        ]

        if len(self.requests[user_id]) < self.max_requests:
            self.requests[user_id].append(current_time)
            return True

        return False