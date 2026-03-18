import math

class Normalizer:
    @staticmethod
    def normalize(values):
        magnitude = math.sqrt(sum(v**2 for v in values))

        if magnitude == 0:
            return values

        return [v / magnitude for v in values]