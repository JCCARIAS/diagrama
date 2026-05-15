import re

from LexicalAnalyzer.TokenDefinition import Token


class LexicalAnalyzer:

    def __init__(self, errorManager):

        self.errorManager = errorManager

        self.reservedWords = {

            "programa": "PALABRA_RESERVADA",
            "si": "PALABRA_RESERVADA",
            "entonces": "PALABRA_RESERVADA",
            "fin": "PALABRA_RESERVADA",
            "mientras": "PALABRA_RESERVADA",
            "hacer": "PALABRA_RESERVADA",
            "alerta": "PALABRA_RESERVADA",
            "reporte": "PALABRA_RESERVADA",

            "verdadero": "BOOLEANO",
            "falso": "BOOLEANO",

            "entero": "TIPO",
            "decimal": "TIPO",
            "cadena": "TIPO",
            "booleano": "TIPO"
        }

    # =========================================
    # ANALYZE
    # =========================================
    def analyze(self, sourceCode):

        tokens = []

        lines = sourceCode.split("\n")

        for lineNumber, line in enumerate(lines, start=1):

            # =========================
            # IGNORAR COMENTARIOS
            # =========================
            if line.strip().startswith("//"):
                continue

            if line.strip().startswith("#"):
                continue

            column = 1

            words = re.findall(
                r'".*?"|==|!=|>=|<=|[A-Za-z_][A-Za-z0-9_]*|\d+\.\d+|\d+|[+\-*/=><;()]',
                line
            )

            for word in words:

                token = self.identifyToken(
                    word,
                    lineNumber,
                    column
                )

                if token:
                    tokens.append(token)

                column += len(word) + 1

        return tokens

    # =========================================
    # IDENTIFY TOKEN
    # =========================================
    def identifyToken(self, word, line, column):

        # =====================================
        # RESERVED WORDS
        # =====================================
        if word in self.reservedWords:

            return Token(
                self.reservedWords[word],
                word,
                line,
                column
            )

        # =====================================
        # INTEGER
        # =====================================
        elif re.fullmatch(r'\d+', word):

            return Token(
                "NUMERO_ENTERO",
                word,
                line,
                column
            )

        # =====================================
        # DECIMAL
        # =====================================
        elif re.fullmatch(r'\d+\.\d+', word):

            return Token(
                "NUMERO_DECIMAL",
                word,
                line,
                column
            )

        # =====================================
        # STRING
        # =====================================
        elif re.fullmatch(r'".*"', word):

            return Token(
                "CADENA_TEXTO",
                word,
                line,
                column
            )

        # =====================================
        # IDENTIFIER
        # =====================================
        elif re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', word):

            return Token(
                "IDENTIFICADOR",
                word,
                line,
                column
            )

        # =====================================
        # ASSIGNMENT
        # =====================================
        elif word == "=":

            return Token(
                "OPERADOR_ASIGNACION",
                word,
                line,
                column
            )

        # =====================================
        # ARITHMETIC
        # =====================================
        elif word in ["+", "-", "*", "/"]:

            return Token(
                "OPERADOR_ARITMETICO",
                word,
                line,
                column
            )

        # =====================================
        # RELATIONAL
        # =====================================
        elif word in [">", "<", ">=", "<=", "==", "!="]:

            return Token(
                "OPERADOR_RELACIONAL",
                word,
                line,
                column
            )

        # =====================================
        # SEMICOLON
        # =====================================
        elif word == ";":

            return Token(
                "PUNTO_Y_COMA",
                word,
                line,
                column
            )

        # =====================================
        # PARENTESIS
        # =====================================
        elif word in ["(", ")"]:

            return Token(
                "PARENTESIS",
                word,
                line,
                column
            )

        # =====================================
        # ERROR
        # =====================================
        self.errorManager.add(
            "LEXICO",
            f"Símbolo inválido '{word}'",
            line,
            column
        )

        return None