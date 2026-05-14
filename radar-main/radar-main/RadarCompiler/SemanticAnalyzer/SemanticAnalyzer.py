from SemanticAnalyzer.SymbolTable import SymbolTable
from SemanticAnalyzer.SemanticErrorHandler import SemanticErrorHandler


class SemanticAnalyzer:

    def __init__(self, tokens):
        self.tokens = tokens
        self.current = 0

        self.symbolTable = SymbolTable()
        self.errorHandler = SemanticErrorHandler()

    # =========================
    # MAIN
    # =========================
    def analyze(self):

        while self.current < len(self.tokens):

            token = self.tokens[self.current]

            if token.lexeme == "programa":
                self.current += 1

            elif token.tokenType == "TIPO":
                self.processDeclaration()

            elif token.tokenType == "IDENTIFICADOR":
                self.processAssignment()

            elif token.lexeme in ["alerta", "reporte"]:
                self.processFunctionCall()

            elif token.lexeme == "si":
                self.processCondition()

            else:
                self.current += 1

        return (
            self.symbolTable.getAllSymbols(),
            self.errorHandler.getErrors()
        )

    # =========================
    # DECLARATION
    # =========================
    def processDeclaration(self):

        dataType = self.tokens[self.current].lexeme
        self.current += 1

        if self.current >= len(self.tokens):
            return

        identifier = self.tokens[self.current]
        variableName = identifier.lexeme

        if self.symbolTable.symbolExists(variableName):
            self.errorHandler.addError(
                "SEMANTICO",
                f"Variable '{variableName}' duplicada"
            )
        else:
            self.symbolTable.addSymbol(variableName, dataType)

        self.current += 1

        if self.current < len(self.tokens):
            self.current += 1

    # =========================
    # ASSIGNMENT (MEJORADO)
    # =========================
    def processAssignment(self):

        variableName = self.tokens[self.current].lexeme

        if not self.symbolTable.symbolExists(variableName):
            self.errorHandler.addError(
                "SEMANTICO",
                f"Variable '{variableName}' no declarada"
            )

        expectedType = self.symbolTable.getType(variableName)

        self.current += 1

        if self.current >= len(self.tokens):
            return

        if self.tokens[self.current].tokenType != "OPERADOR_ASIGNACION":
            self.errorHandler.addError("SEMANTICO", "Se esperaba '='")
            return

        self.current += 1

        if self.current >= len(self.tokens):
            return

        valueToken = self.tokens[self.current]

        # =========================
        # EXPRESIONES BÁSICAS
        # =========================
        if valueToken.tokenType == "IDENTIFICADOR":
            if not self.symbolTable.symbolExists(valueToken.lexeme):
                self.errorHandler.addError(
                    "SEMANTICO",
                    f"Variable '{valueToken.lexeme}' no declarada"
                )

        # =========================
        # VALIDACION TIPOS
        # =========================
        if expectedType == "entero" and valueToken.tokenType != "NUMERO_ENTERO":
            self.errorHandler.addError("SEMANTICO", f"Se esperaba entero en '{variableName}'")

        elif expectedType == "decimal" and valueToken.tokenType not in ["NUMERO_DECIMAL", "NUMERO_ENTERO"]:
            self.errorHandler.addError("SEMANTICO", f"Se esperaba decimal en '{variableName}'")

        elif expectedType == "cadena" and valueToken.tokenType != "CADENA_TEXTO":
            self.errorHandler.addError("SEMANTICO", f"Se esperaba cadena en '{variableName}'")

        elif expectedType == "booleano" and valueToken.tokenType != "BOOLEANO":
            self.errorHandler.addError("SEMANTICO", f"Se esperaba booleano en '{variableName}'")

        self.current += 1

        if self.current < len(self.tokens):
            self.current += 1

    # =========================
    # ALERTA / REPORTE
    # =========================
    def processFunctionCall(self):

        func = self.tokens[self.current].lexeme
        self.current += 1

        if self.current < len(self.tokens):
            self.current += 1  # (

        if self.current >= len(self.tokens):
            return

        param = self.tokens[self.current]

        if param.tokenType != "CADENA_TEXTO":
            self.errorHandler.addError(
                "SEMANTICO",
                f"{func} solo acepta cadenas"
            )

        self.current += 1

        if self.current < len(self.tokens):
            self.current += 1  # )

        if self.current < len(self.tokens):
            self.current += 1  # ;

    # =========================
    # CONDICION SI
    # =========================
    def processCondition(self):

        self.current += 1  # si

        if self.current >= len(self.tokens):
            return

        left = self.tokens[self.current]

        self.current += 1

        if self.current >= len(self.tokens):
            return

        operator = self.tokens[self.current]

        self.current += 1

        if self.current >= len(self.tokens):
            return

        right = self.tokens[self.current]

        # validación básica de condición
        if operator.tokenType != "OPERADOR_RELACIONAL":
            self.errorHandler.addError(
                "SEMANTICO",
                "Condición inválida en 'si'"
            )

        self.current += 1