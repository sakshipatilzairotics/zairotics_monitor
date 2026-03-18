class Encoder:
    @staticmethod
    def label_encode(categories):
        unique = list(set(categories))
        return [unique.index(c) for c in categories]