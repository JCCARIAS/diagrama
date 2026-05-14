class Token:

    def __init__(self, tokenType, lexeme, line, column):

        self.tokenType = tokenType
        self.lexeme = lexeme
        self.line = line
        self.column = column


    def __str__(self):

        return f"{self.tokenType:<25} {self.lexeme}"