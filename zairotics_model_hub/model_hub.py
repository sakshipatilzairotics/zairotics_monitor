class ModelHub:
    def __init__(self):
        self.models = {}

    def register_model(self, name, model_function):
        self.models[name] = model_function

    def get_model(self, name):
        return self.models.get(name)

    def list_models(self):
        return list(self.models.keys())