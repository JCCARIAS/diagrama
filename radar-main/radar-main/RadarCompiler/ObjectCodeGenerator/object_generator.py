class ObjectCodeGenerator:

    def __init__(self, quadruples):
        self.quadruples = quadruples
        self.objectCode = []

    def generate(self):

        for q in self.quadruples:

            op = q.operator
            a1 = q.arg1
            a2 = q.arg2
            res = q.result

            # =========================
            # ASIGNACIÓN
            # =========================
            if op == "=":
                self.objectCode.append(f"MOV {res}, {a1}")

            # =========================
            # ARITMÉTICA STACK
            # =========================
            elif op == "+":
                self.objectCode.append(f"LOAD {a1}")
                self.objectCode.append(f"LOAD {a2}")
                self.objectCode.append("ADD")
                self.objectCode.append(f"STORE {res}")

            elif op == "-":
                self.objectCode.append(f"LOAD {a1}")
                self.objectCode.append(f"LOAD {a2}")
                self.objectCode.append("SUB")
                self.objectCode.append(f"STORE {res}")

            # =========================
            # COMPARACIONES
            # =========================
            elif op == ">":
                self.objectCode.append(f"LOAD {a1}")
                self.objectCode.append(f"PUSH {a2}")
                self.objectCode.append("GT")
                self.objectCode.append(f"STORE {res}")

            elif op == "<":
                self.objectCode.append(f"LOAD {a1}")
                self.objectCode.append(f"PUSH {a2}")
                self.objectCode.append("LT")
                self.objectCode.append(f"STORE {res}")

            elif op == "==":
                self.objectCode.append(f"LOAD {a1}")
                self.objectCode.append(f"PUSH {a2}")
                self.objectCode.append("EQ")
                self.objectCode.append(f"STORE {res}")

            # =========================
            # SALTOS
            # =========================
            elif op == "JF":
                self.objectCode.append(f"JMPF {res}")

            elif op == "JMP":
                self.objectCode.append(f"JMP {res}")

            elif op == "LABEL":
                self.objectCode.append(f"{res}:")

            # =========================
            # CONCATENACIÓN
            # =========================
            elif op == "CONCAT":
                self.objectCode.append(f"LOAD {a1}")
                self.objectCode.append(f"LOAD {a2}")
                self.objectCode.append("CONCAT")
                self.objectCode.append(f"STORE {res}")

            # =========================
            # FUNCIONES
            # =========================
            elif op == "ALERTA":
                self.objectCode.append(f"LOAD {a1}")
                self.objectCode.append("ALERTA")

            elif op == "REPORTE":
                self.objectCode.append(f"LOAD {a1}")
                self.objectCode.append("REPORTE")

        # =========================
        # FIN PROGRAMA
        # =========================
        self.objectCode.append("HALT")

        return self.objectCode