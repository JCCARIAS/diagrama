class VirtualMachine:

    def __init__(self, code):
        self.code = code
        self.pc = 0
        self.stack = []
        self.memory = {}
        self.labels = self._map_labels()

    def _map_labels(self):
        labels = {}
        for i, instr in enumerate(self.code):
            if isinstance(instr, str) and instr.endswith(":"):
                labels[instr[:-1]] = i
        return labels

    def _resolve(self, value):

        if value in self.memory:
            return self.memory[value]

        if value == "verdadero":
            return True
        if value == "falso":
            return False

        try:
            if isinstance(value, str):
                if value.replace('.', '', 1).isdigit():
                    return float(value) if "." in value else int(value)
        except:
            pass

        return value

    def run(self):

        while self.pc < len(self.code):

            instr = self.code[self.pc].strip()

            if not instr or instr.endswith(":"):
                self.pc += 1
                continue

            parts = instr.split()
            op = parts[0]

            if op == "MOV":
                self.memory[parts[1].replace(",", "")] = self._resolve(parts[2])

            elif op == "LOAD":
                value = " ".join(parts[1:])
                self.stack.append(self._resolve(value))

            elif op == "PUSH":
                value = " ".join(parts[1:])
                self.stack.append(self._resolve(value))

            elif op == "ADD":
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a + b)

            elif op == "SUB":
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a - b)

            elif op == "GT":
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(float(a) > float(b))

            elif op == "LT":
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(float(a) < float(b))

            elif op == "EQ":
                b = self.stack.pop()
                a = self.stack.pop()
                self.stack.append(a == b)

            elif op == "JMP":
                self.pc = self.labels[parts[1]]
                continue

            elif op == "JMPF":
                cond = self.stack.pop()
                if not cond:
                    self.pc = self.labels[parts[1]]
                    continue

            elif op == "ALERTA":
                value = self.stack.pop()
                print("ALERTA:", value)

            elif op == "REPORTE":
                value = self.stack.pop()
                print("REPORTE:", value)

            elif op == "HALT":
                break

            self.pc += 1

        return True