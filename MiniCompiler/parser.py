# Very small recursive-descent parser for assignment statements and simple expressions
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0
        self.current_token = tokens[self.pos] if tokens else None

    def eat(self, token_type):
        if self.current_token and self.current_token[0] == token_type:
            self.pos += 1
            if self.pos < len(self.tokens):
                self.current_token = self.tokens[self.pos]
            else:
                self.current_token = None
        else:
            raise SyntaxError(f"Expected {token_type} but got {self.current_token}")

    def parse(self):
        # parse a sequence of statements until tokens exhausted
        while self.current_token:
            self.statement()
        return True

    def statement(self):
        if self.current_token[0] == "ID":
            self.assignment()
        else:
            raise SyntaxError(f"Unexpected token in statement: {self.current_token}")

    def assignment(self):
        # ID ASSIGN expression END
        var_name = self.current_token[1]
        self.eat("ID")
        self.eat("ASSIGN")
        self.expression()
        self.eat("END")

    def expression(self):
        self.term()
        while self.current_token and self.current_token[0] == "OP":
            self.eat("OP")
            self.term()

    def term(self):
        if not self.current_token:
            raise SyntaxError("Unexpected end of input in term")
        if self.current_token[0] == "NUMBER":
            self.eat("NUMBER")
        elif self.current_token[0] == "ID":
            self.eat("ID")
        elif self.current_token[0] == "LPAREN":
            self.eat("LPAREN")
            self.expression()
            self.eat("RPAREN")
        else:
            raise SyntaxError(f"Unexpected token in term: {self.current_token}")
