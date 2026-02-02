"""
Võimaldab teha mitu tehet korraga (nt 2+3-1).
Programm töötab tsüklis ja lõpetab sisestusega 'x'.
Kennet Ots IS25
"""

import ast
import operator
import math


# LUBATUD TEHTED 

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}

FUNCTIONS = {
    "sqrt": math.sqrt,
    "abs": abs,
}


# AVALDISE HINDAMINE

def evaluate(node):
    """Hindab matemaatilise avaldise AST-puud rekursiivselt."""
    if isinstance(node, ast.Constant):  # arv
        return node.value

    if isinstance(node, ast.BinOp):  # binaarne tehe
        left = evaluate(node.left)
        right = evaluate(node.right)
        return OPERATORS[type(node.op)](left, right)

    if isinstance(node, ast.UnaryOp):  # nt -5
        return OPERATORS[type(node.op)](evaluate(node.operand))

    if isinstance(node, ast.Call):  # funktsioonid (sqrt, abs)
        func_name = node.func.id
        if func_name not in FUNCTIONS:
            raise ValueError("Lubamatu funktsioon")
        args = [evaluate(arg) for arg in node.args]
        return FUNCTIONS[func_name](*args)

    raise ValueError("Vigane avaldis")


def calculate(expression):
    """Parsib ja arvutab matemaatilise avaldise."""
    tree = ast.parse(expression, mode="eval")
    return evaluate(tree.body)


#  PEAPROGRAMM 

def main():
    """Kalkulaatori tsükkel."""
    print("=== AVALDISE KALKULAATOR ===")
    print("Näited:")
    print("  2+3-1")
    print("  5*2+4")
    print("  sqrt(9)+1")
    print("Väljumiseks sisesta: x\n")

    while True:
        user_input = input("Sisesta avaldis: ")

        if user_input.lower() == "x":
            print("Programm lõpetatud.")
            break

        try:
            result = calculate(user_input)
            print("Tulemus:", result)
        except Exception as error:
            print("Viga:", error)


if __name__ == "__main__":
    main()
