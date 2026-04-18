import ast
import operator




ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
}





def evaluate(expression):

    try:
        tree = ast.parse(expression, mode="eval")
        return _eval_node(tree.body)
    
    except ZeroDivisionError:
        return None, "Error: Division by zero."
    
    except Exception:
        return None, "Error: Invalid expression."




def _eval_node(node):

    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    
    elif isinstance(node, ast.BinOp) and type(node.op) in ALLOWED_OPERATORS:
        left = _eval_node(node.left)
        right = _eval_node(node.right)
        return ALLOWED_OPERATORS[type(node.op)](left, right)
    
    elif isinstance(node, ast.UnaryOp) and type(node.op) in ALLOWED_OPERATORS:
        operand = _eval_node(node.operand)
        return ALLOWED_OPERATORS[type(node.op)](operand)
    
    else:
        raise ValueError("Unsupported expression.")