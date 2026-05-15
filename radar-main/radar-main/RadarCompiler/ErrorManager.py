class ErrorManager:

    def __init__(self):

        self.errors = []

    # =========================================
    # ADD ERROR
    # =========================================
    def add(self, error_type, message, line=None, column=None):

        self.errors.append({
            "type": error_type,
            "message": message,
            "line": line,
            "column": column
        })

    # =========================================
    # HAS ERRORS
    # =========================================
    def has_errors(self):

        return len(self.errors) > 0

    # =========================================
    # CLEAR
    # =========================================
    def clear(self):

        self.errors = []

    # =========================================
    # GET ERRORS
    # =========================================
    def get_errors(self):

        return self.errors

    # =========================================
    # PRINT
    # =========================================
    def print_errors(self):

        print("\nERRORES:\n")

        for e in self.errors:

            line = e["line"]
            column = e["column"]

            location = ""

            if line is not None:
                location += f" Línea {line}"

            if column is not None:
                location += f" Columna {column}"

            print(
                f"[{e['type']}] "
                f"{e['message']}"
                f"{location}"
            )