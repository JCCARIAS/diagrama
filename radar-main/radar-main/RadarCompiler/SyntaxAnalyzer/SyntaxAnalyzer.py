class SyntaxAnalyzer:

    def __init__(self, tokens, errorManager):

        self.tokens = tokens
        self.current = 0
        self.errorManager = errorManager


    # =========================
    # MAIN ANALYSIS
    # =========================
    def analyze(self):

        while self.current < len(self.tokens):

            token = self.tokens[self.current]

            if token.lexeme == "programa":
                self.parseProgram()

            elif token.tokenType == "TIPO":
                self.parseDeclaration()

            elif token.tokenType == "IDENTIFICADOR":
                self.parseAssignment()

            elif token.lexeme == "si":
                self.parseIf()

            else:
                self.current += 1

        return self.errorManager.get_errors()


    # =========================
    # PROGRAM
    # =========================
    def parseProgram(self):

        self.current += 1

        if self.current >= len(self.tokens):
            self.errorManager.add("SINTACTICO", "Falta nombre del programa")
            return

        if self.tokens[self.current].tokenType != "IDENTIFICADOR":
            self.errorManager.add("SINTACTICO", "Nombre de programa inválido")
            return

        self.current += 1

        if self.current >= len(self.tokens):
            self.errorManager.add("SINTACTICO", "Falta ';' en programa")
            return

        if self.tokens[self.current].tokenType != "PUNTO_Y_COMA":
            self.errorManager.add("SINTACTICO", "Se esperaba ';'")
            return

        self.current += 1


    # =========================
    # DECLARATION
    # =========================
    def parseDeclaration(self):

        self.current += 1

        if self.current >= len(self.tokens):
            self.errorManager.add("SINTACTICO", "Declaración incompleta")
            return

        if self.tokens[self.current].tokenType != "IDENTIFICADOR":
            self.errorManager.add("SINTACTICO", "Se esperaba identificador")
            return

        self.current += 1

        if self.current >= len(self.tokens):
            self.errorManager.add("SINTACTICO", "Falta ';'")
            return

        if self.tokens[self.current].tokenType != "PUNTO_Y_COMA":
            self.errorManager.add("SINTACTICO", "Se esperaba ';'")
            return

        self.current += 1


    # =========================
    # ASSIGNMENT
    # =========================
    def parseAssignment(self):

        # IDENTIFICADOR ya leído
        self.current += 1

        if self.current >= len(self.tokens):
            self.errorManager.add("SINTACTICO", "Asignación incompleta")
            return

        if self.tokens[self.current].tokenType != "OPERADOR_ASIGNACION":
            self.errorManager.add("SINTACTICO", "Se esperaba '='")
            return

        self.current += 1

        if self.current >= len(self.tokens):
            self.errorManager.add("SINTACTICO", "Expresión inválida")
            return

        # expresión (simplificada)
        self.current += 1

        if self.current >= len(self.tokens):
            self.errorManager.add("SINTACTICO", "Falta ';'")
            return

        if self.tokens[self.current].tokenType != "PUNTO_Y_COMA":
            self.errorManager.add("SINTACTICO", "Se esperaba ';'")
            return

        self.current += 1


    # =========================
    # IF STRUCTURE
    # =========================
    def parseIf(self):

        self.current += 1

        if self.current >= len(self.tokens):
            self.errorManager.add("SINTACTICO", "IF incompleto")
            return

        # condición izquierda
        self.current += 1

        if self.current >= len(self.tokens):
            return

        if self.tokens[self.current].tokenType != "OPERADOR_RELACIONAL":
            self.errorManager.add("SINTACTICO", "Operador relacional esperado")
            return

        self.current += 1

        if self.current >= len(self.tokens):
            return

        # condición derecha
        self.current += 1

        if self.current >= len(self.tokens):
            return

        if self.tokens[self.current].lexeme != "entonces":
            self.errorManager.add("SINTACTICO", "Falta 'entonces'")
            return

        self.current += 1