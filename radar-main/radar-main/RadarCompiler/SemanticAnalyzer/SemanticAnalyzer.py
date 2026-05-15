from SemanticAnalyzer.SymbolTable import SymbolTable
from SemanticAnalyzer.SemanticErrorHandler import SemanticErrorHandler


class SemanticAnalyzer:

    def __init__(self, tokens=None):

        self.tokens = tokens if tokens else []
        self.symbolTable = {}
        self.errors = []

    # =========================
    # DECLARAR VARIABLE
    # =========================
    def declareVariable(self, name, varType):

        if name in self.symbolTable:
            self.errors.append(
                f"[SEMANTICO] Variable duplicada: {name}"
            )
            return

        self.symbolTable[name] = varType

    # =========================
    # VALIDAR VARIABLE
    # =========================
    def validateVariable(self, name):

        if name not in self.symbolTable:
            self.errors.append(
                f"[SEMANTICO] Variable no declarada: {name}"
            )
            return False

        return True

    # =========================
    # VALIDAR ASIGNACION
    # =========================
    def validateAssignment(self, name, valueType):

        if not self.validateVariable(name):
            return

        declaredType = self.symbolTable[name]

        # permitir entero -> decimal
        if declaredType == "decimal" and valueType == "entero":
            return

        if declaredType != valueType:
            self.errors.append(
                f"[SEMANTICO] Tipos incompatibles: "
                f"{name} es {declaredType} "
                f"y recibe {valueType}"
            )

    # =========================
    # VALIDAR CONDICION
    # =========================
    def validateCondition(self, leftType, rightType):

        numeric = ["entero", "decimal"]

        # entero y decimal compatibles
        if leftType in numeric and rightType in numeric:
            return

        if leftType != rightType:
            self.errors.append(
                f"[SEMANTICO] Comparacion invalida entre "
                f"{leftType} y {rightType}"
            )

    # =========================
    # OBTENER TIPO
    # =========================
    def getType(self, value):

        if isinstance(value, bool):
            return "booleano"

        if isinstance(value, int):
            return "entero"

        if isinstance(value, float):
            return "decimal"

        if isinstance(value, str):

            # cadenas
            if value.startswith('"') and value.endswith('"'):
                return "cadena"

            # booleanos
            if value == "verdadero" or value == "falso":
                return "booleano"

            # variable declarada
            if value in self.symbolTable:
                return self.symbolTable[value]

            # decimal textual
            try:
                if "." in value:
                    float(value)
                    return "decimal"
            except:
                pass

            # entero textual
            try:
                int(value)
                return "entero"
            except:
                pass

        return "desconocido"

    # =========================
    # ANALISIS GENERAL
    # =========================
    def analyze(self):

        return self.symbolTable, self.errors

    # =========================
    # ERRORES
    # =========================
    def hasErrors(self):

        return len(self.errors) > 0

    def getErrors(self):

        return self.errors

    # =========================
    # TABLA DE SIMBOLOS
    # =========================
    def getSymbolTable(self):

        return self.symbolTable