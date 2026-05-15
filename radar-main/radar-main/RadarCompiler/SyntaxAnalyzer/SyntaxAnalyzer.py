class SyntaxAnalyzer:

    def __init__(self, tokens, errorManager):

        self.tokens = tokens
        self.current = 0
        self.errorManager = errorManager

    # =========================================
    # ANALYZE
    # =========================================
    def analyze(self):

        while self.current < len(self.tokens):

            token = self.tokens[self.current]

            # =====================================
            # PROGRAMA
            # =====================================
            if token.lexeme == "programa":

                self.current += 1

                if not self._expect("IDENTIFICADOR"):
                    return

                if not self._expect("PUNTO_Y_COMA"):
                    return

            # =====================================
            # DECLARACION
            # =====================================
            elif token.tokenType == "TIPO":

                self.current += 1

                if not self._expect("IDENTIFICADOR"):
                    return

                if not self._expect("PUNTO_Y_COMA"):
                    return

            # =====================================
            # ASIGNACION
            # =====================================
            elif token.tokenType == "IDENTIFICADOR":

                self.parseAssignment()

            # =====================================
            # IF
            # =====================================
            elif token.lexeme == "si":

                self.parseIf()

            # =====================================
            # WHILE
            # =====================================
            elif token.lexeme == "mientras":

                self.parseWhile()

            # =====================================
            # FUNCIONES
            # =====================================
            elif token.lexeme in ["alerta", "reporte"]:

                self.parseFunction()

            else:
                self.current += 1

        return self.errorManager.get_errors()

    # =========================================
    # ASSIGNMENT
    # =========================================
    def parseAssignment(self):

        self.current += 1

        if not self._expect("OPERADOR_ASIGNACION"):
            return

        while (
            self.current < len(self.tokens)
            and self.tokens[self.current].tokenType != "PUNTO_Y_COMA"
        ):
            self.current += 1

        if not self._expect("PUNTO_Y_COMA"):
            return

    # =========================================
    # IF
    # =========================================
    def parseIf(self):

        while (
            self.current < len(self.tokens)
            and self.tokens[self.current].lexeme != "fin"
        ):
            self.current += 1

        if self.current < len(self.tokens):
            self.current += 1

    # =========================================
    # WHILE
    # =========================================
    def parseWhile(self):

        while (
            self.current < len(self.tokens)
            and self.tokens[self.current].lexeme != "fin"
        ):
            self.current += 1

        if self.current < len(self.tokens):
            self.current += 1

    # =========================================
    # FUNCTION
    # =========================================
    def parseFunction(self):

        while (
            self.current < len(self.tokens)
            and self.tokens[self.current].lexeme != ";"
        ):
            self.current += 1

        if self.current < len(self.tokens):
            self.current += 1

    # =========================================
    # EXPECT
    # =========================================
    def _expect(self, tokenType):

        if self.current >= len(self.tokens):

            self.errorManager.add(
                "SINTACTICO",
                "Fin inesperado"
            )

            return False

        token = self.tokens[self.current]

        if token.tokenType != tokenType:

            self.errorManager.add(
                "SINTACTICO",
                f"Se esperaba {tokenType} y llegó {token.tokenType}",
                token.line,
                token.column
            )

            return False

        self.current += 1

        return True