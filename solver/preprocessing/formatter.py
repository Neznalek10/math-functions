class ExpressionFormatter:
    # ---- Replacing commonly used other operations so the computer understands ----
    REPLACEMENTS = {" ": "", ":": "/", "^": "**", ",": "."}

    def __init__(self, raw_expression):
        self.raw_expression = raw_expression

    def normalize(self):
        formatted_expression = self.raw_expression
        for old, new in self.REPLACEMENTS.items():
            formatted_expression = formatted_expression.replace(old, new)
        return formatted_expression
