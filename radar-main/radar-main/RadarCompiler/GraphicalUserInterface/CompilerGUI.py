import tkinter as tk
from tkinter import filedialog, scrolledtext

from LexicalAnalyzer.LexicalAnalyzer import LexicalAnalyzer
from SyntaxAnalyzer.SyntaxAnalyzer import SyntaxAnalyzer
from SemanticAnalyzer.SemanticAnalyzer import SemanticAnalyzer
from IntermediateCodeGenerator.IntermediateCodeGenerator import IntermediateCodeGenerator
from ObjectCodeGenerator.ObjectCodeGenerator import ObjectCodeGenerator
from VirtualMachine.VirtualMachine import VirtualMachine
from ErrorManager import ErrorManager


class CompilerGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("RadarScript Compiler - UMG")
        self.root.geometry("950x650")

        self.sourceCode = ""

        # ========================
        # BOTONES
        # ========================
        self.btnLoad = tk.Button(root, text="Cargar archivo .rdr", command=self.loadFile)
        self.btnLoad.pack(pady=5)

        self.btnCompile = tk.Button(root, text="Compilar", command=self.compile)
        self.btnCompile.pack(pady=5)

        # ========================
        # OUTPUT
        # ========================
        self.output = scrolledtext.ScrolledText(root, width=120, height=35)
        self.output.pack()

    # ========================
    # CARGAR ARCHIVO
    # ========================
    def loadFile(self):

        filePath = filedialog.askopenfilename(
            filetypes=[("RadarScript", "*.rdr")]
        )

        if filePath:

            with open(filePath, "r", encoding="utf-8") as file:
                self.sourceCode = file.read()

            self.output.insert(tk.END, "Archivo cargado correctamente\n\n")

    # ========================
    # COMPILAR
    # ========================
    def compile(self):

        self.output.delete(1.0, tk.END)

        if not self.sourceCode:
            self.output.insert(tk.END, "ERROR: No hay archivo cargado\n")
            return

        self.output.insert(tk.END, "INICIANDO COMPILADOR RADARSCRIPT\n\n")

        # ========================
        # ERROR MANAGER
        # ========================
        errorManager = ErrorManager()

        # ========================
        # LEXICO
        # ========================
        lexer = LexicalAnalyzer(errorManager)
        tokens = lexer.analyze(self.sourceCode)

        self.output.insert(tk.END, "TOKENS GENERADOS\n")
        for t in tokens:
            self.output.insert(tk.END, str(t) + "\n")

        if errorManager.has_errors():
            self.output.insert(tk.END, "\nERRORES LÉXICOS\n")
            return

        self.output.insert(tk.END, "\nLEXICO OK\n\n")

        # ========================
        # SINTACTICO
        # ========================
        parser = SyntaxAnalyzer(tokens, errorManager)
        parser.analyze()

        if errorManager.has_errors():
            self.output.insert(tk.END, "ERRORES SINTÁCTICOS\n")
            return

        self.output.insert(tk.END, "SINTACTICO OK\n\n")

        # ========================
        # SEMÁNTICO
        # ========================
        semantic = SemanticAnalyzer(tokens)
        symbolTable, semErrors = semantic.analyze()

        if semErrors:
            self.output.insert(tk.END, "ERRORES SEMÁNTICOS\n")
            for e in semErrors:
                self.output.insert(tk.END, str(e) + "\n")
            return

        self.output.insert(tk.END, "SEMANTICO OK\n\n")

        self.output.insert(tk.END, "TABLA DE SIMBOLOS:\n")
        for k, v in symbolTable.items():
            self.output.insert(tk.END, f"{k} : {v}\n")

        # ========================
        # INTERMEDIO
        # ========================
        intermediate = IntermediateCodeGenerator(tokens)
        quadruples = intermediate.generate()

        self.output.insert(tk.END, "\nCODIGO INTERMEDIO:\n")
        for q in quadruples:
            self.output.insert(tk.END, str(q) + "\n")

        # ========================
        # OBJETO
        # ========================
        objectGen = ObjectCodeGenerator(quadruples)
        objCode = objectGen.generate()

        self.output.insert(tk.END, "\nCODIGO OBJETO:\n")
        for line in objCode:
            self.output.insert(tk.END, line + "\n")

        # ========================
        # VM (EJECUCIÓN FINAL)
        # ========================
        vm = VirtualMachine(objCode)
        result = vm.run()

        self.output.insert(tk.END, "\nSALIDA FINAL:\n")
        self.output.insert(tk.END, result)

        self.output.insert(tk.END, "\nCOMPILACION TERMINADA\n")