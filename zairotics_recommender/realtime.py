class RealTimeRecommender:
    def __init__(self, recommender):
        self.recommender = recommender

    def user_action(self, user, item):
        self.recommender.add_item(user, item)

        result = self.recommender.recommend(user)

        return result