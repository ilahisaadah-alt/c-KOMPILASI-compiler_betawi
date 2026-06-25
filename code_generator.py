def generate(ast):

    lines = []

    for node in ast:

        # =====================
        # ASSIGN
        # =====================
        if node["type"] == "ASSIGN":

            value = node["value"]

            # assignment biasa
            if not isinstance(value, dict):

                if value == "iye":
                    value = "True"

                elif value == "kaga":
                    value = "False"

                elif value == "kosong":
                    value = "None"

                lines.append(
                    f"{node['name']} = {value}"
                )

            # assignment ekspresi
            else:

                left = value["left"]
                op = value["operator"]
                right = value["right"]

                lines.append(
                    f"{node['name']} = {left} {op} {right}"
                )

        # =====================
        # INPUT
        # =====================
        elif node["type"] == "INPUT":

            lines.append(
                f"{node['name']} = input('Masukkan {node['name']}: ')"
            )

        # =====================
        # PRINT
        # =====================
        elif node["type"] == "PRINT":

            lines.append(
                f"print({node['name']})"
            )

        # =====================
        # IF
        # =====================
        elif node["type"] == "IF":

            lines.append(
                f"if {node['name']} {node['operator']} {node['value']}:"
            )

            lines.append(
                "    print('Kondisi Benar')"
            )

    return "\n".join(lines)