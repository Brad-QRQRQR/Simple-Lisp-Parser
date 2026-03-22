# Builtin implementations
def builtin_plus(args):
    return sum(_ensure_int(a) for a in args)

def builtin_minus(args):
    if len(args) != 2:
        raise RuntimeError("'-' expects exactly 2 args")
    return _ensure_int(args[0]) - _ensure_int(args[1])

def builtin_mul(args):
    prod = 1
    for a in args:
        prod *= _ensure_int(a)
    return prod

def builtin_div(args):
    if len(args) != 2:
        raise RuntimeError("'/' expects exactly 2 args")
    a, b = _ensure_int(args[0]), _ensure_int(args[1])
    if b == 0:
        raise RuntimeError("Division by zero")
    # truncate toward zero (like C++)
    return int(a / b)

def builtin_mod(args):
    if len(args) != 2:
        raise RuntimeError("mod expects 2 args")
    a, b = _ensure_int(args[0]), _ensure_int(args[1])
    return a % b

def builtin_gt(args):
    if len(args) != 2:
        raise RuntimeError("> expects 2 args")
    return _ensure_int(args[0]) > _ensure_int(args[1])

def builtin_lt(args):
    if len(args) != 2:
        raise RuntimeError("< expects 2 args")
    return _ensure_int(args[0]) < _ensure_int(args[1])

def builtin_eq(args):
    if len(args) < 2:
        raise RuntimeError("= expects at least 2 args")
    first = args[0]
    for other in args[1:]:
        if first != other:
            return False
    return True

def builtin_and(args):
    for a in args:
        if not a:
            return False
    return True

def builtin_or(args):
    for a in args:
        if a:
            return True
    return False

def builtin_not(args):
    if len(args) != 1:
        raise RuntimeError("not expects 1 arg")
    return not bool(args[0])

def _ensure_int(x):
    if not isinstance(x, int):
        raise RuntimeError("Expected number")
    return x