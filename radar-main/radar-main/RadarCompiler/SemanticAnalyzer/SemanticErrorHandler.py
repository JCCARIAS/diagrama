class SemanticErrorHandler:

    def __init__(self):
        self.errors = []

    def addError(self, errorType, message):
        self.errors.append(f"[{errorType}] {message}")

    def getErrors(self):
        return self.errors

    def hasErrors(self):
        return len(self.errors) > 0