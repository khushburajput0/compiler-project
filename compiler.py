from lexer import tokenize
from parser_ast import parse
from semantic import validate
from codegen import generate_code

def compile_dsl(filename):
    print("\n" + "="*45)
    print("   Automation DSL Compiler - Team CompileX")
    print("="*45 + "\n")

    with open(filename, 'r') as f:
        source_code = f.read()

    print("[Step 1] Lexical Analysis (Tokenizing)...")
    tokens = tokenize(source_code)
    print(f"  Tokens: {tokens}\n")

    print("[Step 2] Parsing & AST Generation...")
    ast = parse(tokens)
    print(f"  AST: {ast}\n")

    print("[Step 3] Semantic Analysis...")
    validate(ast)
    print()

    print("[Step 4] Code Generation...")
    generate_code(ast)

    print("\n" + "="*45)
    print(" Compilation Successful!")
    print(" Run: python assistant.py")
    print("="*45 + "\n")

if __name__ == '__main__':
    compile_dsl('rules.dsl')