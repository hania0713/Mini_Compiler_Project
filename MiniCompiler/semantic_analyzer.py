from symbol_table import SymbolTable

class SemanticAnalyzer:
    def __init__(self, tokens):
        self.tokens = tokens
        self.symbol_table = SymbolTable()

    def analyze(self):
        declared = set()
        i = 0
        while i < len(self.tokens):
            tok = self.tokens[i]
            if tok[0] == "ID" and i+1 < len(self.tokens) and self.tokens[i+1][0] == "ASSIGN":
                # declaration / first assignment considered declaration
                declared.add(tok[1])
                self.symbol_table.add(tok[1], None)
                i += 1
            elif tok[0] == "ID" and tok[1] not in declared:
                print(f"Semantic Error: Variable '{tok[1]}' used before declaration.")
            i += 1
        return self.symbol_table
