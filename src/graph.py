import math
import re
import matplotlib.pyplot as plt



def _insert_implicit_multiplication(expr: str) -> str:
    """Insert * for implicit multiplication (e.g. 3x -> 3*x, )( -> )*( )."""
    # number followed by variable/constant: 3x -> 3*x  (avoid scientific notation 1e5)
    expr = re.sub(r'(\d)(?![eE])([a-zA-Z])', r'\1*\2', expr)
    # variable/constant followed by number: x2 -> x*2
    expr = re.sub(r'([a-zA-Z])(\d)', r'\1*\2', expr)
    # ) followed by (
    expr = re.sub(r'\)\(', ')*(', expr)
    # ) followed by number/variable: )x -> )*x
    expr = re.sub(r'\)([a-zA-Z\d])', r')*\1', expr)
    # number/variable followed by (: 3( -> 3*(
    expr = re.sub(r'([a-zA-Z\d])\(', r'\1*(', expr)
    return expr


def graph(calc: str, bounds: int=12) -> list:
    calc = _insert_implicit_multiplication(calc)
    allowed_names = {k: v for k, v in math.__dict__.items() if not k.startswith("__")}
    output = []
    for x in range(-bounds, bounds + 1):
        allowed_names["x"] = x
        try:
            output.append(eval(calc, {"__builtins__": {}}, allowed_names))
            
        except ZeroDivisionError:
            output.append(0)  # Handle things like 1/x
            
    return output



def plot(values: list, bounds: int=12) -> None:
    plt.plot(range(-bounds, bounds + 1), values)
    
    plt.title("Graph")
    plt.xlabel("X-Axis")
    plt.ylabel("Y-Axis")

    plt.savefig("graph.png", dpi=300, bbox_inches="tight")
    plt.close()