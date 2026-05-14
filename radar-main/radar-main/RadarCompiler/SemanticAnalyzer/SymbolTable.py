class SymbolTable:

    def __init__(self):

        self.symbols = {}


    def addSymbol(self, name, dataType):

        self.symbols[name] = dataType


    def symbolExists(self, name):

        return name in self.symbols


    def getType(self, name):

        return self.symbols.get(name)


    def getAllSymbols(self):

        return self.symbols