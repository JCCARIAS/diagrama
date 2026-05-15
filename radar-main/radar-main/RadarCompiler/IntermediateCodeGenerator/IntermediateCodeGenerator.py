from IntermediateCodeGenerator.Quadruple import Quadruple
from IntermediateCodeGenerator.TemporaryManager import TemporaryManager


class IntermediateCodeGenerator:

    def __init__(self, tokens):

        self.tokens = tokens
        self.current = 0

        self.quadruples = []

        self.tempManager = TemporaryManager()

        self.labelCount = 0

    # =========================================
    # GENERATE
    # =========================================
    def generate(self):

        while self.current < len(self.tokens):

            token = self.tokens[self.current]

            # =========================================
            # ASIGNACIONES
            # =========================================
            if self.isAssignment():
                self.processAssignment()
                continue

            # =========================================
            # IF
            # =========================================
            elif token.lexeme == "si":
                self.processIf()
                continue

            # =========================================
            # WHILE
            # =========================================
            elif token.lexeme == "mientras":
                self.processWhile()
                continue

            # =========================================
            # ALERTA
            # =========================================
            elif token.lexeme == "alerta":
                self.processAlert()
                continue

            # =========================================
            # REPORTE
            # =========================================
            elif token.lexeme == "reporte":
                self.processReport()
                continue

            self.current += 1

        return self.quadruples

    # =========================================
    # DETECTAR ASIGNACIÓN
    # =========================================
    def isAssignment(self):

        return (
            self.current + 1 < len(self.tokens)
            and self.tokens[self.current].tokenType == "IDENTIFICADOR"
            and self.tokens[self.current + 1].lexeme == "="
        )

    # =========================================
    # NUEVA LABEL
    # =========================================
    def newLabel(self):

        label = f"L{self.labelCount}"
        self.labelCount += 1

        return label

    # =========================================
    # ASIGNACIÓN
    # =========================================
    def processAssignment(self):

        left = self.tokens[self.current].lexeme

        # saltar id =
        self.current += 2

        first = self.tokens[self.current]

        # =========================================
        # OPERACIÓN
        # =========================================
        if (
            self.current + 2 < len(self.tokens)
            and self.tokens[self.current + 1].tokenType == "OPERADOR_ARITMETICO"
        ):

            operator = self.tokens[self.current + 1].lexeme
            second = self.tokens[self.current + 2]

            temp = self.tempManager.generateTemporary()

            self.quadruples.append(
                Quadruple(
                    operator,
                    first.lexeme,
                    second.lexeme,
                    temp
                )
            )

            self.quadruples.append(
                Quadruple(
                    "=",
                    temp,
                    "-",
                    left
                )
            )

            self.current += 3

        else:

            self.quadruples.append(
                Quadruple(
                    "=",
                    first.lexeme,
                    "-",
                    left
                )
            )

            self.current += 1

        self.skipSemicolon()

    # =========================================
    # IF
    # =========================================
    def processIf(self):

        self.current += 1

        left = self.tokens[self.current].lexeme
        self.current += 1

        operator = self.tokens[self.current].lexeme
        self.current += 1

        right = self.tokens[self.current].lexeme
        self.current += 1

        temp = self.tempManager.generateTemporary()

        self.quadruples.append(
            Quadruple(
                operator,
                left,
                right,
                temp
            )
        )

        falseLabel = self.newLabel()

        self.quadruples.append(
            Quadruple(
                "JF",
                temp,
                "-",
                falseLabel
            )
        )

        # saltar entonces
        self.current += 1

        # =========================================
        # BLOQUE
        # =========================================
        while (
            self.current < len(self.tokens)
            and self.tokens[self.current].lexeme != "fin"
        ):

            if self.tokens[self.current].lexeme == "alerta":
                self.processAlert()
                continue

            if self.tokens[self.current].lexeme == "reporte":
                self.processReport()
                continue

            self.current += 1

        self.quadruples.append(
            Quadruple(
                "LABEL",
                "-",
                "-",
                falseLabel
            )
        )

        # saltar fin
        self.current += 1

        self.skipSemicolon()

    # =========================================
    # WHILE
    # =========================================
    def processWhile(self):

        startLabel = self.newLabel()
        endLabel = self.newLabel()

        self.quadruples.append(
            Quadruple(
                "LABEL",
                "-",
                "-",
                startLabel
            )
        )

        self.current += 1

        left = self.tokens[self.current].lexeme
        self.current += 1

        operator = self.tokens[self.current].lexeme
        self.current += 1

        right = self.tokens[self.current].lexeme
        self.current += 1

        temp = self.tempManager.generateTemporary()

        self.quadruples.append(
            Quadruple(
                operator,
                left,
                right,
                temp
            )
        )

        self.quadruples.append(
            Quadruple(
                "JF",
                temp,
                "-",
                endLabel
            )
        )

        # saltar hacer
        self.current += 1

        # =========================================
        # BLOQUE WHILE
        # =========================================
        while (
            self.current < len(self.tokens)
            and self.tokens[self.current].lexeme != "fin"
        ):

            if self.isAssignment():
                self.processAssignment()
                continue

            self.current += 1

        self.quadruples.append(
            Quadruple(
                "JMP",
                "-",
                "-",
                startLabel
            )
        )

        self.quadruples.append(
            Quadruple(
                "LABEL",
                "-",
                "-",
                endLabel
            )
        )

        # saltar fin
        self.current += 1

        self.skipSemicolon()

    # =========================================
    # ALERTA
    # =========================================
    def processAlert(self):

        # alerta (
        self.current += 2

        first = self.tokens[self.current]

        # =========================================
        # CONCAT
        # =========================================
        if (
            self.current + 2 < len(self.tokens)
            and self.tokens[self.current + 1].lexeme == "+"
        ):

            second = self.tokens[self.current + 2]

            temp = self.tempManager.generateTemporary()

            self.quadruples.append(
                Quadruple(
                    "CONCAT",
                    first.lexeme,
                    second.lexeme,
                    temp
                )
            )

            self.quadruples.append(
                Quadruple(
                    "ALERTA",
                    temp,
                    "-",
                    "-"
                )
            )

            self.current += 3

        else:

            self.quadruples.append(
                Quadruple(
                    "ALERTA",
                    first.lexeme,
                    "-",
                    "-"
                )
            )

            self.current += 1

        while (
            self.current < len(self.tokens)
            and self.tokens[self.current].tokenType != "PUNTO_Y_COMA"
        ):
            self.current += 1

        self.skipSemicolon()

    # =========================================
    # REPORTE
    # =========================================
    def processReport(self):

        # reporte (
        self.current += 2

        value = self.tokens[self.current]

        self.quadruples.append(
            Quadruple(
                "REPORTE",
                value.lexeme,
                "-",
                "-"
            )
        )

        while (
            self.current < len(self.tokens)
            and self.tokens[self.current].tokenType != "PUNTO_Y_COMA"
        ):
            self.current += 1

        self.skipSemicolon()

    # =========================================
    # ;
    # =========================================
    def skipSemicolon(self):

        if (
            self.current < len(self.tokens)
            and self.tokens[self.current].tokenType == "PUNTO_Y_COMA"
        ):
            self.current += 1