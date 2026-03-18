class RuleEngine:
    def __init__(self):
        self.rules = []

    def add_rule(self, rule):
        self.rules.append(rule)

    def process(self, data):
        for rule in self.rules:
            if rule.condition(data):
                rule.action(data)