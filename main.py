from lexer import lexer
from parser import Parser
from tree_visual import print_tree
from ast_builder import build_ast
from semantic import semantic_check
from optimizer import optimize
from code_generator import generate
from symbol_table import show_symbol_table
from syntax_tree import build_syntax_tree

mode_map = {
    "1": "LEXER",
    "2": "PARSETREE",
    "3": "AST",
    "4": "SEMANTIC",
    "5": "OPTIMIZATION",
    "6": "CODEGEN",
    "7": "FULL"
}

print("=== COMPILER MINI BAHASA BETAWI ===")

while True:

    print("\nPilih Mode:")
    print("1. Lexer")
    print("2. Parse Tree")
    print("3. AST")
    print("4. Semantic Analysis")
    print("5. Optimization")
    print("6. Code Generator")
    print("7. Full Compiler")

    pilihan = input("\nPilihan: ")

    MODE = mode_map.get(pilihan, "FULL")

    # LOOP DEMO UNTUK MODE YANG DIPILIH
    while True:

        code = ""

        print("\nMasukkan program.")
        print("Tekan Enter beberapa kali.")
        print("Ketik SELESAI untuk compile.")
        print("Ketik KELUAR untuk kembali ke menu.")

        kembali_menu = False

        while True:

            line = input()

            if line.upper() == "KELUAR":
                kembali_menu = True
                break

            if line.upper() == "SELESAI":
                break

            code += line + "\n"

        if kembali_menu:
            break

        # =====================
        # LEXER
        # =====================
        tokens = lexer(code)

        print("\n===== JENIS TOKEN =====")

        jenis = sorted(
            set(
                token[0]
                for token in tokens
                if token[0] != "EOF"
            )
        )

        for j in jenis:
            print(j)

        print("\nJumlah Jenis Token =", len(jenis))

        print("\n===== TOKEN =====")

        for token in tokens:
            print(token)

        if MODE == "LEXER":
            continue

        # =====================
        # PARSER
        # =====================
        parser = Parser(tokens)

        parse_tree = parser.parse()

        print("\n===== PARSE TREE =====")
        print_tree(parse_tree)

        if MODE == "PARSETREE":
            continue

        # =====================
        # SYNTAX TREE
        # =====================
        syntax_tree = build_syntax_tree(parse_tree)

        print("\n===== SYNTAX TREE =====")
        print_tree(syntax_tree)

        # =====================
        # AST
        # =====================
        ast = build_ast(parse_tree)

        print("\n===== AST =====")
        print(ast)

        if MODE == "AST":
            continue

        # =====================
        # SEMANTIC ANALYSIS
        # =====================
        try:

            symbols = semantic_check(ast)

            show_symbol_table(symbols)

            if MODE == "SEMANTIC":
                continue

        except Exception as e:

            print("\n===== SEMANTIC ERROR =====")
            print(e)

            continue

        # =====================
        # OPTIMIZATION
        # =====================
        optimized = optimize(ast)

        print("\n===== OPTIMIZED AST =====")

        for node in optimized:
            print(node)

        if MODE == "OPTIMIZATION":
            continue

        # =====================
        # CODE GENERATOR
        # =====================
        generated_code = generate(optimized)

        print("\n===== GENERATED PYTHON CODE =====")
        print(generated_code)

        if MODE == "CODEGEN":
            continue

        # =====================
        # OUTPUT
        # =====================
        print("\n===== OUTPUT =====")

        exec(generated_code)