class ErrorManager:

    def __init__(self):
        self.errors = []

    # =========================
    # AGREGAR ERROR
    # =========================
    def add(self, error_type, message, line=None, column=None):

        self.errors.append({
            "type": error_type,
            "message": message,
            "line": line,
            "column": column
        })

    # =========================
    # VERIFICAR ERRORES
    # =========================
    def has_errors(self):
        return len(self.errors) > 0

    # =========================
    # LIMPIAR ERRORES (IMPORTANTE GUI)
    # =========================
    def clear(self):
        self.errors = []

    # =========================
    # OBTENER ERRORES
    # =========================
    def get_errors(self):
        return self.errors

    # =========================
    # IMPRIMIR EN CONSOLA
    # =========================
    def print_errors(self):

        print("\nERRORES ENCONTRADOS:\n")

        for e in self.errors:

            location = ""

            if e["line"] is not None:
                location += f" | Línea {e['line']}"

            if e["column"] is not None:
                location += f" Columna {e['column']}"

            print(f"[{e['type']}] {e['message']}{location}")