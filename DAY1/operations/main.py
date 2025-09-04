from operations import basic_ops
from operations import advanced_ops

def do_op(a,op,b):
    if op == '+':
        return basic_ops.add(a,b)
    elif op == '-':
        return basic_ops.sub(a,b)
    elif op == '*':
        return advanced_ops.multiply(a,b)
    elif op == '/':
        return advanced_ops.safe_divide(a,b)

print(do_op(4,"+",3))