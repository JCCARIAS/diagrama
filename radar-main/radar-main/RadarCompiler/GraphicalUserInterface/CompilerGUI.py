import tkinter as tk
from tkinter import filedialog, scrolledtext

from LexicalAnalyzer.LexicalAnalyzer import LexicalAnalyzer
from SyntaxAnalyzer.SyntaxAnalyzer import SyntaxAnalyzer
from SemanticAnalyzer.SemanticAnalyzer import SemanticAnalyzer
from IntermediateCodeGenerator.IntermediateCodeGenerator import IntermediateCodeGenerator
from ObjectCodeGenerator.object_generator import ObjectCodeGenerator
from ErrorManager import ErrorManager


class CompilerGUI:

    def __init__(self, root):

        self.root = root
        self.root.title("RadarScript Compiler")
        self.root.geometry("900x600")

        self.btnLoad = tk.Button(root, text="Cargar archivo .rdr", command=self.loadFile)
        self.btnLoad.pack()

        self.btnCompile = tk.Button(root, text="Compilar", command=self.compile)
        self.btnCompile.pack()

        self.output = scrolledtext.ScrolledText(root, width=110, height=30)
        self.output.pack()

        self.sourceCode = ""


    def loadFile(self):

        filePath = filedialog.askopenfilename(
            filetypes=[("RadarScript files", "*.rdr")]
        )

        if filePath:

            with open(filePath, "r", encoding="utf-8") as file:
                self.sourceCode = file.read()

            self.output.insert(tk.END, "Archivo cargado correctamente\n\n")


    def compile(self):

        self.output.delete(1.0, tk.END)

        if not self.sourceCode:
            self.output.insert(tk.END, "No hay archivo cargado\n")
            return

        self.output.insert(tk.END, "INICIANDO COMPILADOR RADARSCRIPT\n\n")

        # =========================
        # ERROR MANAGER GLOBAL
        # =========================
        errorManager = ErrorManager()

        # =========================
        # LEXICO
        # =========================
        lexer = LexicalAnalyzer(errorManager)
        tokens = lexer.analyze(self.sourceCode)

        self.output.insert(tk.END, "TOKENS GENERADOS:\n")
        for t in tokens:
            self.output.insert(tk.END, str(t) + "\n")

        if errorManager.has_errors():
            self.output.insert(tk.END, "\nERRORES LÉXICOS ENCONTRADOS\n")
            errorManager.print_errors()
            return

        self.output.insert(tk.END, "\nLEXICO OK\n\n")

        # =========================
        # SINTACTICO
        # =========================
        parser = SyntaxAnalyzer(tokens, errorManager)
        parser.analyze()

        if errorManager.has_errors():
            self.output.insert(tk.END, "\nERRORES SINTÁCTICOS ENCONTRADOS\n")
            errorManager.print_errors()
            return

        self.output.insert(tk.END, "SINTACTICO OK\n\n")

        # =========================
        # SEMANTICO
        # =========================
        semantic = SemanticAnalyzer(tokens)
        symbolTable, semErrors = semantic.analyze()

        if semErrors:
            self.output.insert(tk.END, "\nERRORES SEMÁNTICOS ENCONTRADOS\n")
            for e in semErrors:
                self.output.insert(tk.END, str(e) + "\n")
            return

        self.output.insert(tk.END, "SEMANTICO OK\n\n")

        self.output.insert(tk.END, "TABLA DE SIMBOLOS:\n")
        for k, v in symbolTable.items():
            self.output.insert(tk.END, f"{k} : {v}\n")

        # =========================
        # INTERMEDIO
        # =========================
        intermediate = IntermediateCodeGenerator(tokens)
        quadruples = intermediate.generate()

        self.output.insert(tk.END, "\nCODIGO INTERMEDIO:\n")
        for q in quadruples:
            self.output.insert(tk.END, str(q) + "\n")

        # =========================
        # OBJETO
        # =========================
        objectGen = ObjectCodeGenerator(quadruples)
        objCode = objectGen.generate()

        self.output.insert(tk.END, "\nCODIGO OBJETO:\n")
        for line in objCode:
            self.output.insert(tk.END, line + "\n")

        self.output.insert(tk.END, "\nCOMPILACION TERMINADA\n")