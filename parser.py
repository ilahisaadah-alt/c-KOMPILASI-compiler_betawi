from parse_tree import ParseNode


class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        return self.tokens[self.pos]

    def eat(self, token_type):

        token = self.current()

        if token[0] == token_type:
            self.pos += 1
            return token

        raise SyntaxError(
            f"Expected {token_type}, got {token}"
        )

    def parse(self):

        root = ParseNode("PROGRAM")

        while self.current()[0] != "EOF":

            token = self.current()

           
            # a = 5;
            # =====================
            if (
                token[0] == "IDENTIFIER"
                and self.pos + 1 < len(self.tokens)
                and self.tokens[self.pos + 1][0] == "OPERATOR"
                and self.tokens[self.pos + 1][1] == "="
            ):

                node = ParseNode("ASSIGN")

                ident = self.eat("IDENTIFIER")

                node.add_child(
                    ParseNode(ident[1])
                )

                op = self.eat("OPERATOR")

                if op[1] != "=":
                    raise SyntaxError(
                        "Assignment harus menggunakan ="
                    )

                left = self.current()

                if left[0] == "NUMBER":
                    left = self.eat("NUMBER")

                elif left[0] == "IDENTIFIER":
                    left = self.eat("IDENTIFIER")

                else:
                    raise SyntaxError(
                        "Nilai assignment tidak valid"
                    )

                # cek apakah ada operasi matematika
                if (
                    self.current()[0] == "OPERATOR"
                    and self.current()[1] in ["+", "-", "*", "/"]
                ):

                    op = self.eat("OPERATOR")

                    right = self.current()

                    if right[0] == "NUMBER":
                        right = self.eat("NUMBER")

                    elif right[0] == "IDENTIFIER":
                        right = self.eat("IDENTIFIER")

                    else:
                        raise SyntaxError(
                            "Operand kedua tidak valid"
                        )

                    expr = ParseNode("EXPR")

                    expr.add_child(ParseNode(left[1]))
                    expr.add_child(ParseNode(op[1]))
                    expr.add_child(ParseNode(right[1]))

                    node.add_child(expr)

                else:

                    node.add_child(
                        ParseNode(left[1])
                    )

                self.eat("DELIMITER")

                root.add_child(node)

            # =====================
            # ngomong umur;
            # =====================
            elif token[0] == "BUILTIN" and token[1] == "cetakkin":

                self.eat("BUILTIN")

                node = ParseNode("PRINT")

                ident = self.eat("IDENTIFIER")

                node.add_child(
                    ParseNode(ident[1])
                )

                self.eat("DELIMITER")  # ;

                root.add_child(node)

            # =====================
            # tanya nama;
            # =====================
            elif token[0] == "BUILTIN" and token[1] == "ambilin":

                self.eat("BUILTIN")

                node = ParseNode("INPUT")

                ident = self.eat("IDENTIFIER")

                node.add_child(
                    ParseNode(ident[1])
                )

                self.eat("DELIMITER")  # ;

                root.add_child(node)

            # =====================
            # kalo umur > 17;
            # =====================
            elif token[0] == "KEYWORD" and token[1] == "kalo":

                self.eat("KEYWORD")

                node = ParseNode("IF")

                ident = self.eat("IDENTIFIER")

                node.add_child(
                    ParseNode(ident[1])
                )

                op = self.eat("OPERATOR")

                node.add_child(
                    ParseNode(op[1])
                )

                value = self.current()

                if value[0] == "NUMBER":
                    value = self.eat("NUMBER")

                elif value[0] == "STRING":
                    value = self.eat("STRING")

                else:
                    raise SyntaxError(
                        "Nilai IF tidak valid"
                    )

                node.add_child(
                    ParseNode(value[1])
                )

                self.eat("DELIMITER")

                root.add_child(node)

            else:

                raise SyntaxError(
                    f"Statement tidak dikenali: {token}"
                )

        return root