import tkinter as tk
from tkinter import filedialog, scrolledtext
import os

from LexicalAnalyzer.LexicalAnalyzer import LexicalAnalyzer
from SyntaxAnalyzer.SyntaxAnalyzer import SyntaxAnalyzer
from SemanticAnalyzer.SemanticAnalyzer import SemanticAnalyzer
from IntermediateCodeGenerator.IntermediateCodeGenerator import IntermediateCodeGenerator

from ObjectCodeGenerator.object_generator import ObjectGenerator
from VirtualMachine.VirtualMachine import VirtualMachine

from ErrorManager import ErrorManager


class CompilerGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("RadarScript Compiler - UMG")
        self.root.geometry("1200x750")

        self.sourceCode = ""

        tk.Button(
            root,
            text="Cargar archivo .rdr",
            command=self.loadFile
        ).pack(pady=5)

        tk.Button(
            root,
            text="Compilar",
            command=self.compile
        ).pack(pady=5)

        self.output = scrolledtext.ScrolledText(
            root,
            width=150,
            height=40
        )

        self.output.pack()

    # =====================================================
    # CARGAR ARCHIVO
    # =====================================================
    def loadFile(self):

        filePath = filedialog.askopenfilename(
            filetypes=[("RadarScript Files", "*.rdr")]
        )

        if filePath:

            with open(filePath, "r", encoding="utf-8") as file:
                self.sourceCode = file.read()

            self.output.insert(
                tk.END,
                "Archivo cargado correctamente\n\n"
            )

    # =====================================================
    # COMPILAR
    # =====================================================
    def compile(self):

        self.output.delete(1.0, tk.END)

        if not self.sourceCode:

            self.output.insert(
                tk.END,
                "ERROR: No hay archivo cargado\n"
            )

            return

        self.output.insert(
            tk.END,
            "INICIANDO COMPILADOR RADARSCRIPT\n\n"
        )

        errorManager = ErrorManager()

        # =====================================================
        # LEXICO
        # =====================================================
        lexer = LexicalAnalyzer(errorManager)

        tokens = lexer.analyze(self.sourceCode)

        self.output.insert(
            tk.END,
            "TOKENS GENERADOS:\n"
        )

        for t in tokens:
            self.output.insert(tk.END, str(t) + "\n")

        if errorManager.has_errors():

            self.output.insert(
                tk.END,
                "\nERRORES LEXICOS\n"
            )

            for e in errorManager.get_errors():

                self.output.insert(
                    tk.END,
                    f"{e}\n"
                )

            return

        self.output.insert(
            tk.END,
            "\nLEXICO OK\n\n"
        )

        # =====================================================
        # SINTACTICO
        # =====================================================
        parser = SyntaxAnalyzer(tokens, errorManager)

        parser.analyze()

        if errorManager.has_errors():

            self.output.insert(
                tk.END,
                "\nERRORES SINTACTICOS\n"
            )

            for e in errorManager.get_errors():

                self.output.insert(
                    tk.END,
                    f"{e}\n"
                )

            return

        self.output.insert(
            tk.END,
            "SINTACTICO OK\n\n"
        )

        # =====================================================
        # SEMANTICO
        # =====================================================
        semantic = SemanticAnalyzer(tokens)

        symbolTable, semErrors = semantic.analyze()

        if semErrors:

            self.output.insert(
                tk.END,
                "\nERRORES SEMANTICOS\n"
            )

            for e in semErrors:
                self.output.insert(tk.END, str(e) + "\n")

            return

        self.output.insert(
            tk.END,
            "SEMANTICO OK\n\n"
        )

        # =====================================================
        # TABLA DE SIMBOLOS
        # =====================================================
        self.output.insert(
            tk.END,
            "TABLA DE SIMBOLOS:\n"
        )

        for k, v in symbolTable.items():

            self.output.insert(
                tk.END,
                f"{k} : {v}\n"
            )

        # =====================================================
        # CODIGO INTERMEDIO
        # =====================================================
        intermediate = IntermediateCodeGenerator(tokens)

        quadruples = intermediate.generate()

        self.output.insert(
            tk.END,
            "\nCODIGO INTERMEDIO:\n"
        )

        for q in quadruples:
            self.output.insert(tk.END, str(q) + "\n")

        # =====================================================
        # CODIGO OBJETO
        # =====================================================
        objectGen = ObjectGenerator(quadruples)

        objCode = objectGen.generate()

        self.output.insert(
            tk.END,
            "\nCODIGO OBJETO:\n"
        )

        for line in objCode:
            self.output.insert(tk.END, line + "\n")

        # =====================================================
        # MAQUINA VIRTUAL
        # =====================================================
        vm = VirtualMachine(objCode)

        result = vm.run()

        self.output.insert(
            tk.END,
            "\nSALIDA FINAL:\n"
        )

        self.output.insert(
            tk.END,
            result
        )

        # =====================================================
        # EXPORTAR ARCHIVOS
        # =====================================================
        self.exportFiles(
            tokens,
            symbolTable,
            quadruples,
            objCode
        )

        self.output.insert(
            tk.END,
            "\n\nCOMPILACION TERMINADA\n"
        )

    # =====================================================
    # EXPORTAR ARCHIVOS
    # =====================================================
    def exportFiles(
        self,
        tokens,
        symbolTable,
        quadruples,
        objCode
    ):

        os.makedirs("OutputFiles", exist_ok=True)

        with open(
            "OutputFiles/LexicalOutput.lex",
            "w",
            encoding="utf-8"
        ) as f:

            for t in tokens:
                f.write(str(t) + "\n")

        with open(
            "OutputFiles/SymbolTable.sym",
            "w",
            encoding="utf-8"
        ) as f:

            for k, v in symbolTable.items():
                f.write(f"{k} : {v}\n")

        with open(
            "OutputFiles/IntermediateCodeOutput.int",
            "w",
            encoding="utf-8"
        ) as f:

            for q in quadruples:
                f.write(str(q) + "\n")

        with open(
            "OutputFiles/ObjectCodeOutput.obj",
            "w",
            encoding="utf-8"
        ) as f:

            for line in objCode:
                f.write(line + "\n")