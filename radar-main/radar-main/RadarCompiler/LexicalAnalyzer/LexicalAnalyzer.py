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

    def analyze(self, sourceCode):

        tokens = []
        lines = sourceCode.split("\n")

        for lineNumber, line in enumerate(lines, start=1):

            column = 1

            words = re.findall(
                r'".*?"|==|!=|>=|<=|[A-Za-z_][A-Za-z0-9_]*|\d+\.\d+|\d+|[+\-*/=><;(){}]',
                line
            )

            for word in words:

                token = self.identifyToken(word, lineNumber, column)

                if token:
                    tokens.append(token)

                column += len(word) + 1

        return tokens


    def identifyToken(self, word, line, column):

        # ======================
        # PALABRAS RESERVADAS
        # ======================
        if word in self.reservedWords:

            return Token(
                self.reservedWords[word],
                word,
                line,
                column
            )

        # ======================
        # NUMEROS
        # ======================
        elif re.fullmatch(r'\d+', word):

            return Token("NUMERO_ENTERO", word, line, column)

        elif re.fullmatch(r'\d+\.\d+', word):

            return Token("NUMERO_DECIMAL", word, line, column)

        # ======================
        # CADENAS
        # ======================
        elif re.fullmatch(r'".*"', word):

            return Token("CADENA_TEXTO", word, line, column)

        # ======================
        # IDENTIFICADORES
        # ======================
        elif re.fullmatch(r'[A-Za-z_][A-Za-z0-9_]*', word):

            return Token("IDENTIFICADOR", word, line, column)

        # ======================
        # OPERADORES
        # ======================
        elif word == '=':
            return Token("OPERADOR_ASIGNACION", word, line, column)

        elif word in ['+', '-', '*', '/']:
            return Token("OPERADOR_ARITMETICO", word, line, column)

        elif word in ['>', '<', '>=', '<=', '==', '!=']:
            return Token("OPERADOR_RELACIONAL", word, line, column)

        elif word == ';':
            return Token("PUNTO_Y_COMA", word, line, column)

        elif word in ['(', ')']:
            return Token("PARENTESIS", word, line, column)

        # ======================
        # ERROR LEXICO REAL
        # ======================
        self.errorManager.add(
            "LEXICO",
            f"Símbolo inválido '{word}'",
            line,
            column
        )

        return None