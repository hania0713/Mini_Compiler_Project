from lexer import Lexer
from parser import Parser
from semantic_analyzer import SemanticAnalyzer
from intermediate_code import IntermediateCodeGenerator
from code_generator import CodeGenerator
import os

def read_multiline():
    print("Enter your code. Finish with a line that contains only END (in uppercase) and press Enter.")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == 'END':
            break
        lines.append(line + '\n')
    return ''.join(lines)

def run_compiler(code):
    print("=== Mini Compiler ===\n")

    # Lexical Analysis
    print("[1] Lexical Analysis:")
    lexer = Lexer(code)
    try:
        tokens = lexer.tokenize()
    except Exception as e:
        print('Lexer error:', e)
        return
    for t in tokens:
        print(t)

    # Syntax Analysis
    print("\n[2] Syntax Analysis:")
    parser = Parser(tokens)
    try:
        parser.parse()
        print("Syntax OK ✅")
    except Exception as e:
        print("Syntax Error ❌", e)
        return

    # Semantic Analysis
    print("\n[3] Semantic Analysis:")
    analyzer = SemanticAnalyzer(tokens)
    sym_table = analyzer.analyze()
    print("Symbol Table:", sym_table)

    # Intermediate Code
    print("\n[4] Intermediate Code (3-address style):")
    icg = IntermediateCodeGenerator(tokens)
    try:
        icg_code = icg.generate()
    except Exception as e:
        print('ICG error:', e)
        return
    for line in icg_code:
        print(line)

    # Final Code Generation
    print("\n[5] Assembly-like Code:")
    asm = CodeGenerator(icg_code)
    asm_code = asm.generate()
    for line in asm_code:
        print(line)

def main():
    print('Choose input mode:')
    print('1. Type/paste code in console (finish with a line: END)')
    print('2. Read from test_input.txt file (if exists)')
    choice = input('Enter 1 or 2: ').strip()
    if choice == '2' and os.path.exists('test_input.txt'):
        with open('test_input.txt','r') as f:
            code = f.read()
    else:
        code = read_multiline()
    run_compiler(code)

if __name__ == '__main__':
    main()
