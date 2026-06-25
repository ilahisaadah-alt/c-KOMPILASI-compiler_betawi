def build_ast(parse_tree):

    ast = []

    for node in parse_tree.children:

        # =====================
        # ASSIGN
        # =====================
        if node.name == "ASSIGN":

            value_node = node.children[1]

            # assignment biasa
            if value_node.name != "EXPR":

                ast.append({
                    "type": "ASSIGN",
                    "name": node.children[0].name,
                    "value": value_node.name
                })

            # assignment ekspresi
            else:

                ast.append({
                    "type": "ASSIGN",
                    "name": node.children[0].name,
                    "value": {
                        "type": "EXPR",
                        "left": value_node.children[0].name,
                        "operator": value_node.children[1].name,
                        "right": value_node.children[2].name
                    }
                })

        # =====================
        # PRINT
        # =====================
        elif node.name == "PRINT":

            ast.append({
                "type": "PRINT",
                "name": node.children[0].name
            })

        # =====================
        # INPUT
        # =====================
        elif node.name == "INPUT":

            ast.append({
                "type": "INPUT",
                "name": node.children[0].name
            })

        # =====================
        # IF
        # =====================
        elif node.name == "IF":

            ast.append({
                "type": "IF",
                "name": node.children[0].name,
                "operator": node.children[1].name,
                "value": node.children[2].name
            })

    return ast