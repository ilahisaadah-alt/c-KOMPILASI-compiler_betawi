def optimize(ast):

    print("\n===== CODE OPTIMIZATION =====")

    optimized = []

    for node in ast:

        if (
            node["type"] == "ASSIGN"
            and isinstance(node["value"], dict)
        ):

            expr = node["value"]

            left = expr["left"]
            op = expr["operator"]
            right = expr["right"]

            # Constant Folding
            if left.isdigit() and right.isdigit():

                left = int(left)
                right = int(right)

                if op == "+":
                    result = left + right

                elif op == "-":
                    result = left - right

                elif op == "*":
                    result = left * right

                elif op == "/":
                    result = left / right

                node = {
                    "type": "ASSIGN",
                    "name": node["name"],
                    "value": str(result)
                }

        optimized.append(node)

    print("Constant Folding Complete")

    return optimized