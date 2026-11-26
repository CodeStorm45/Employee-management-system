import ast

code = "x = 10 + 20"

tree = ast.parse(code)

print(ast.dump(tree, indent=4))