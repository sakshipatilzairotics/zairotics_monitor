from .similarity import Similarity

class Recommender:
    def __init__(self):
        self.user_data = {}

    def add_user(self, user, items=None):
        if items is None:
            items = set()
        self.user_data[user] = set(items)

    def add_item(self, user, item):
        if user not in self.user_data:
            self.add_user(user)

        self.user_data[user].add(item)

    def recommend(self, target_user, min_similarity=0.1):
        if target_user not in self.user_data:
            return {}

        scores = {}
        target_items = self.user_data[target_user]

        for user, items in self.user_data.items():
            if user == target_user:
                continue

            common = len(target_items & items)

            if common == 0:
                continue

            for item in items:
                if item not in target_items:
                    scores[item] = scores.get(item, 0) + common

        recommendations = sorted(scores.items(), key=lambda x: x[1], reverse=True)

        return {
            "user": target_user,
            "recommendations": [item for item, score in recommendations]
        }