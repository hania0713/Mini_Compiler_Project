import re

class Lexer:
    def __init__(self, code):
        self.code = code
        self.tokens = []
        self.token_specification = [
            ("NUMBER", r'\d+'),
            ("ID", r'[A-Za-z_]\w*'),
            ("ASSIGN", r'='),
            ("END", r';'),
            ("OP", r'[+\-*/]'),
            ("LPAREN", r'\('),
            ("RPAREN", r'\)'),
            ("LBRACE", r'\{'),
            ("RBRACE", r'\}'),
            ("COMPARE", r'<=|>=|==|!=|<|>'),
            ("NEWLINE", r'\n'),
            ("SKIP", r'[ \t]+'),
            ("MISMATCH", r'.'),
        ]

    def tokenize(self):
        tok_regex = '|'.join('(?P<%s>%s)' % pair for pair in self.token_specification)
        line_num = 1
        for mo in re.finditer(tok_regex, self.code):
            kind = mo.lastgroup
            value = mo.group()
            if kind == "NUMBER":
                value = int(value)
            elif kind == "NEWLINE":
                line_num += 1
                continue
            elif kind == "SKIP":
                continue
            elif kind == "MISMATCH":
                raise RuntimeError(f"Unexpected token: {value} at line {line_num}")
            self.tokens.append((kind, value))
        return self.tokens
