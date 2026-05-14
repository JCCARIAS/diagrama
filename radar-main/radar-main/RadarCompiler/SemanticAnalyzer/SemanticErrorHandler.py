class SemanticErrorHandler:

    def __init__(self):

        self.errors = []


    def addError(self, message):

        self.errors.append(message)


    def getErrors(self):

        return self.errors