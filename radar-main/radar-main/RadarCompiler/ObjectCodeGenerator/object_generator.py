class ObjectCodeGenerator:

    def __init__(self, quadruples):
        self.quadruples = quadruples
        self.code = []

    def generate(self):

        for q in self.quadruples:

            op = q.operator
            arg1 = q.arg1
            arg2 = q.arg2
            result = q.result

            if op == "=":
                self.code.append(f"MOV {result}, {arg1}")

            elif op == "+":
                self.code.append(f"LOAD {arg1}")
                self.code.append(f"PUSH {arg2}")
                self.code.append("ADD")
                self.code.append(f"STORE {result}")

            elif op == "-":
                self.code.append(f"LOAD {arg1}")
                self.code.append(f"PUSH {arg2}")
                self.code.append("SUB")
                self.code.append(f"STORE {result}")

            elif op == ">":
                self.code.append(f"LOAD {arg1}")
                self.code.append(f"PUSH {arg2}")
                self.code.append("GT")
                self.code.append(f"STORE {result}")

            elif op == "<":
                self.code.append(f"LOAD {arg1}")
                self.code.append(f"PUSH {arg2}")
                self.code.append("LT")
                self.code.append(f"STORE {result}")

            elif op == "==":
                self.code.append(f"LOAD {arg1}")
                self.code.append(f"PUSH {arg2}")
                self.code.append("EQ")
                self.code.append(f"STORE {result}")

            elif op == "CONCAT":
                self.code.append(f"LOAD {arg1}")
                self.code.append(f"LOAD {arg2}")
                self.code.append("CONCAT")
                self.code.append(f"STORE {result}")

            elif op == "JF":
                self.code.append(f"LOAD {arg1}")
                self.code.append(f"JMPF {result}")

            elif op == "JMP":
                self.code.append(f"JMP {result}")

            elif op == "LABEL":
                self.code.append(f"{result}:")

            elif op == "ALERTA":
                self.code.append(f"LOAD {arg1}")
                self.code.append("ALERTA")

            elif op == "REPORTE":
                self.code.append(f"LOAD {arg1}")
                self.code.append("REPORTE")

        self.code.append("HALT")
        return self.code