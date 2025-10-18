class SymbolTable:
    def __init__(self):
        self.table = {}

    def add(self, name, value=None):
        self.table[name] = value

    def get(self, name):
        return self.table.get(name, None)

    def __str__(self):
        return str(self.table)
