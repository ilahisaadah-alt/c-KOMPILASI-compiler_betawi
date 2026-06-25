def print_tree(node, prefix="", is_last=True):

    connector = "└── " if is_last else "├── "

    print(prefix + connector + node.name)

    prefix += "    " if is_last else "│   "

    for i, child in enumerate(node.children):
        is_child_last = i == len(node.children) - 1
        print_tree(child, prefix, is_child_last)