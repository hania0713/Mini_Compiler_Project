class SymbolInfo:
    def __init__(self, name, var_type=None, scope='global', value=None):
        self.name = name
        self.var_type = var_type
        self.scope = scope
        self.value = value

    def __repr__(self):
        return f"<{self.name}, type={self.var_type}, scope={self.scope}, value={self.value}>"

class SymbolTable:
    def __init__(self):
        self.table = {}

    def add(self, name, var_type=None, scope='global', value=None):
        self.table[name] = SymbolInfo(name, var_type, scope, value)

    def get(self, name):
        return self.table.get(name)

    def exists(self, name):
        return name in self.table

    def __str__(self):
        return "\n".join(str(info) for info in self.table.values())
