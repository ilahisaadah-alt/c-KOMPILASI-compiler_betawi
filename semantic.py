def semantic_check(ast):

    symbol_table = {}

    print("\n===== SEMANTIC ANALYSIS =====")

    for node in ast:

        if node["type"] == "ASSIGN":

            value = node["value"]

            # assignment biasa
            if not isinstance(value, dict):

                symbol_table[node["name"]] = value

            # assignment ekspresi
            else:

                left = value["left"]
                right = value["right"]

                # cek variabel kiri
                if left.isidentifier():
                    if left not in symbol_table:
                        raise Exception(
                            f"Semantic Error: Variabel '{left}' belum dideklarasikan"
                        )

                # cek variabel kanan
                if right.isidentifier():
                    if right not in symbol_table:
                        raise Exception(
                            f"Semantic Error: Variabel '{right}' belum dideklarasikan"
                        )

                symbol_table[node["name"]] = "EXPR"

        elif node["type"] == "INPUT":

            symbol_table[node["name"]] = None

        elif node["type"] == "PRINT":

            if node["name"] not in symbol_table:

                raise Exception(
                    f"Semantic Error: Variabel '{node['name']}' belum dideklarasikan"
                )

        elif node["type"] == "IF":

            if node["name"] not in symbol_table:

                raise Exception(
                    f"Semantic Error: Variabel '{node['name']}' belum dideklarasikan"
                )

    print("Semantic Valid")

    return symbol_table