def show_symbol_table(table):

    print("\n===== SYMBOL TABLE =====")

    print("+------------+------------+")
    print("| Variabel   | Nilai      |")
    print("+------------+------------+")

    for k, v in table.items():
        print(f"| {k:<10} | {str(v):<10} |")

    print("+------------+------------+")