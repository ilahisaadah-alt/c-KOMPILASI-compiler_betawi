from parse_tree import ParseNode


def build_syntax_tree(parse_tree):

    root = ParseNode("PROGRAM")

    for node in parse_tree.children:

        # =====================
        # DECLARATION -> ASSIGN
        # =====================
        if node.name == "DECLARATION":

            assign = ParseNode("ASSIGN")

            assign.add_child(
                ParseNode(node.children[1].name)
            )

            assign.add_child(
                ParseNode(node.children[2].name)
            )

            root.add_child(assign)

        # =====================
        # PRINT
        # =====================
        elif node.name == "PRINT":

            p = ParseNode("PRINT")

            p.add_child(
                ParseNode(node.children[0].name)
            )

            root.add_child(p)

        # =====================
        # INPUT
        # =====================
        elif node.name == "INPUT":

            inp = ParseNode("INPUT")

            inp.add_child(
                ParseNode(node.children[0].name)
            )

            root.add_child(inp)

        # =====================
        # IF
        # =====================
        elif node.name == "IF":

            if_node = ParseNode("IF")

            if_node.add_child(
                ParseNode(node.children[0].name)
            )

            if_node.add_child(
                ParseNode(node.children[1].name)
            )

            if_node.add_child(
                ParseNode(node.children[2].name)
            )

            root.add_child(if_node)

    return root