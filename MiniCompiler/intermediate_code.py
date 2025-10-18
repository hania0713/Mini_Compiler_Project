# A simple stack-based pass to create 3-address like code for expressions
class IntermediateCodeGenerator:
    def __init__(self, tokens):
        self.tokens = tokens
        self.temp_count = 0
        self.icg = []

    def new_temp(self):
        self.temp_count += 1
        return f"T{self.temp_count}"

    def generate(self):
        # For simplicity: scan tokens and when we see pattern ID ASSIGN expr END
        i = 0
        while i < len(self.tokens):
            if self.tokens[i][0] == 'ID' and i+1 < len(self.tokens) and self.tokens[i+1][0] == 'ASSIGN':
                target = self.tokens[i][1]
                i += 2
                # collect expression tokens until END
                expr_tokens = []
                while i < len(self.tokens) and self.tokens[i][0] != 'END':
                    expr_tokens.append(self.tokens[i])
                    i += 1
                # convert simple binary expression left-to-right with temps
                stack = []
                for kind, val in expr_tokens:
                    if kind in ('NUMBER', 'ID'):
                        stack.append(str(val))
                    elif kind == 'OP':
                        if len(stack) < 2:
                            raise RuntimeError('Not enough operands for operator ' + val)
                        left = stack.pop(0)  # left-associative
                        right = stack.pop(0)
                        temp = self.new_temp()
                        self.icg.append(f"{temp} = {left} {val} {right}")
                        # push temp at front to allow further left-assoc ops
                        stack.insert(0, temp)
                # final assign
                if stack:
                    self.icg.append(f"{target} = {stack[0]}")
                else:
                    # assignment of single literal/ID handled above
                    pass
            else:
                i += 1
        return self.icg
