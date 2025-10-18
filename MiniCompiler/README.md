# MiniCompiler (CSE 430 Project) - Python

This mini compiler demonstrates the basic phases of compilation:
Lexical Analysis → Syntax Analysis → Semantic Analysis → Intermediate Code Generation → Simple Code Generation.

## Files
- `main.py` : master runner. Run this to execute all phases.
- `lexer.py` : tokenizer.
- `parser.py` : simple recursive-descent parser.
- `semantic_analyzer.py` : checks variable usage (basic).
- `intermediate_code.py` : generates simple 3-address style code.
- `code_generator.py` : converts ICG into small assembly-like instructions.
- `symbol_table.py` : symbol table implementation.
- `test_input.txt` : example source code.
   ```
