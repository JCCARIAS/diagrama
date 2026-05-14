from IntermediateCodeGenerator.Quadruple import Quadruple
from IntermediateCodeGenerator.TemporaryManager import TemporaryManager


class IntermediateCodeGenerator:

    def __init__(self, tokens):
        self.tokens = tokens
        self.current = 0
        self.quadruples = []
        self.tempManager = TemporaryManager()
        self.labelCount = 0

    # =========================
    # MAIN
    # =========================
    def generate(self):

        while self.current < len(self.tokens):

            token = self.tokens[self.current]

            if token.tokenType == "IDENTIFICADOR":
                self.processAssignment()

            elif token.lexeme == "si":
                self.processIf()

            elif token.lexeme == "mientras":
                self.processWhile()

            else:
                self.current += 1

        return self.quadruples

    # =========================
    # ASSIGNMENT
    # =========================
    def processAssignment(self):

        left = self.tokens[self.current].lexeme
        self.current += 1

        if self.current >= len(self.tokens):
            return

        self.current += 1  # =

        right = self.tokens[self.current].lexeme

        # cuádruplo directo (básico)
        quad = Quadruple("=", right, "-", left)
        self.quadruples.append(quad)

        self.current += 1

    # =========================
    # IF
    # =========================
    def processIf(self):

        self.current += 1  # si

        left = self.tokens[self.current].lexeme
        self.current += 1

        op = self.tokens[self.current].lexeme
        self.current += 1

        right = self.tokens[self.current].lexeme
        self.current += 1

        temp = self.tempManager.generateTemporary()

        self.quadruples.append(
            Quadruple(op, left, right, temp)
        )

        labelFalse = self.newLabel()

        self.quadruples.append(
            Quadruple("JF", temp, "-", labelFalse)
        )

        # entonces
        self.current += 1

        # (aquí iría bloque real en versión completa)

        self.quadruples.append(
            Quadruple("LABEL", "-", "-", labelFalse)
        )

        self.current += 1  # fin

    # =========================
    # WHILE (OBLIGATORIO)
    # =========================
    def processWhile(self):

        self.current += 1  # mientras

        startLabel = self.newLabel()
        endLabel = self.newLabel()

        self.quadruples.append(
            Quadruple("LABEL", "-", "-", startLabel)
        )

        left = self.tokens[self.current].lexeme
        self.current += 1

        op = self.tokens[self.current].lexeme
        self.current += 1

        right = self.tokens[self.current].lexeme
        self.current += 1

        temp = self.tempManager.generateTemporary()

        self.quadruples.append(
            Quadruple(op, left, right, temp)
        )

        self.quadruples.append(
            Quadruple("JF", temp, "-", endLabel)
        )

        # saltar cuerpo (simplificado)
        self.current += 1

        self.quadruples.append(
            Quadruple("JMP", "-", "-", startLabel)
        )

        self.quadruples.append(
            Quadruple("LABEL", "-", "-", endLabel)
        )

    # =========================
    # LABELS
    # =========================
    def newLabel(self):
        label = f"L{self.labelCount}"
        self.labelCount += 1
        return label