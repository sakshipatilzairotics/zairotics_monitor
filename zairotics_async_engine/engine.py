import asyncio

class AsyncEngine:

    def __init__(self):
        self.tasks = []

    def add_task(self, coro):
        self.tasks.append(coro)

    async def run_all(self):
        results = await asyncio.gather(*self.tasks)
        return results