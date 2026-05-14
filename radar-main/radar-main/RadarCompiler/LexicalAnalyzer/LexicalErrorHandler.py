class LexicalErrorHandler:

    def __init__(self):

        self.errors = []


    def addError(self, message, line, column):

        errorMessage = f"LEXICAL ERROR -> {message} | Line: {line} Column: {column}"

        self.errors.append(errorMessage)


    def getErrors(self):

        return self.errors