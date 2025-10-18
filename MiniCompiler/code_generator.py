# Very small assembly-like code generator
class CodeGenerator:
    def __init__(self, icg):
        self.icg = icg
        self.asm_code = []

    def generate(self):
        for instr in self.icg:
            # instr like "T1 = a + b" or "c = T1"
            if '=' in instr:
                left, right = instr.split('=', 1)
                left = left.strip()
                right = right.strip()
                # for expressions we output MOV/ADD/etc when possible
                parts = right.split()
                if len(parts) == 3 and parts[1] in ['+','-','*','/']:
                    a, op, b = parts
                    # simple mapping
                    if op == '+':
                        self.asm_code.append(f"MOV R1, {a}")
                        self.asm_code.append(f"ADD R1, {b}")
                        self.asm_code.append(f"MOV {left}, R1")
                    elif op == '-':
                        self.asm_code.append(f"MOV R1, {a}")
                        self.asm_code.append(f"SUB R1, {b}")
                        self.asm_code.append(f"MOV {left}, R1")
                    elif op == '*':
                        self.asm_code.append(f"MOV R1, {a}")
                        self.asm_code.append(f"MUL R1, {b}")
                        self.asm_code.append(f"MOV {left}, R1")
                    elif op == '/':
                        self.asm_code.append(f"MOV R1, {a}")
                        self.asm_code.append(f"DIV R1, {b}")
                        self.asm_code.append(f"MOV {left}, R1")
                else:
                    # direct move
                    self.asm_code.append(f"MOV {left}, {right}")
        return self.asm_code
