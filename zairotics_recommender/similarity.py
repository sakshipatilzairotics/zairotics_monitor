class Similarity:
    @staticmethod
    def jaccard(set1, set2):
        intersection = len(set1 & set2)
        union = len(set1 | set2)

        if union == 0:
            return 0

        return intersection / union