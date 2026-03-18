class Scaler:
    @staticmethod
    def min_max_scale(values):
        min_val = min(values)
        max_val = max(values)

        if max_val - min_val == 0:
            return values

        return [(v - min_val) / (max_val - min_val) for v in values]