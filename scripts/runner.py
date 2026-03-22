from lark import Tree, Token
from collections import ChainMap
from .calculation import *

BUILTINS = {
    "+": builtin_plus,
    "-": builtin_minus,
    "*": builtin_mul,
    "/": builtin_div,
    "mod": builtin_mod,
    ">": builtin_gt,
    "<": builtin_lt,
    "=": builtin_eq,
    "and": builtin_and,
    "or": builtin_or,
    "not": builtin_not,
}

# Closure representation
class Closure:
    def __init__(self, params, body, env) -> None:
        self.params = params
        self.body = body
        self.env = env

    def __repr__(self) -> str:
        return f"<Closure params={self.params}>"

class MiniLispInterpretor:
    def __init__(self) -> None:
        self.global_env = ChainMap({})

    def is_atom(self, x) -> bool:
        return not isinstance(x, list)

    def eval_program(self, stmts):
        for s in stmts:
            self.eval_stmt(s, self.global_env)

    def eval_stmt(self, s, env):
        if self.is_atom(s):
            return self.eval_expr(s, env)
        
        # print(s, s[0] in BUILTINS, self.is_atom(s))
        if len(s) == 1 and s[0] in BUILTINS:
            raise RuntimeError("")

        if len(s) == 0:
            raise RuntimeError("Empty list")

        # special encoded forms
        if s[0] == "__define":
            name = s[1]
            expr = s[2]
            if name in env.maps[0]:
                raise RuntimeError(f"Redefinition of {name} not allowed")
            # placeholder for recursion support
            env.maps[0][name] = None
            val = self.eval_expr(expr, env)
            if isinstance(val, Closure):
                # ensure closure.env sees self name for recursion
                val.env = val.env.new_child({name: val})
            env.maps[0][name] = val
            return val

        if s[0] == "__print":
            which = s[1]
            expr = s[2]
            val = self.eval_expr(expr, env)
            if which == "print-num":
                if not isinstance(val, int):
                    raise RuntimeError("print-num expects a number")
                print(val)
            else:
                print("#t" if val else "#f")
            return None

        return self.eval_expr(s, env)

    def eval_expr(self, expr, env):
        # atoms
        if self.is_atom(expr):
            if isinstance(expr, int) or isinstance(expr, bool):
                return expr
            name = expr
            if name in env:
                return env[name]
            else:
                raise RuntimeError(f"Unbound identifier: {name}")

        # lists (s-expr)
        if len(expr) == 0:
            raise RuntimeError("Empty s-expression")

        head = expr[0]

        # special form: if
        if head == "if":
            if len(expr) != 4:
                raise RuntimeError("if requires 3 arguments")
            cond = self.eval_expr(expr[1], env)
            return self.eval_expr(expr[2], env) if cond else self.eval_expr(expr[3], env)

        # special form: fun
        if head == "fun":
            if len(expr) != 3:
                raise RuntimeError("fun requires param-list and body")
            params_list = expr[1]
            if not isinstance(params_list, list):
                raise RuntimeError("fun param list must be a list")
            params = []
            for p in params_list:
                if not isinstance(p, str):
                    raise RuntimeError("param names must be identifiers")
                params.append(p)
            body = expr[2]
            # capture current env as closure env (child so later mutations don't break)
            closure_env = env.new_child({})
            return Closure(params, body, closure_env)

        # Evaluate head (operator name or closure)
        if isinstance(head, list):
            fn = self.eval_expr(head, env)
        elif isinstance(head, str):
            # if builtin operator string (e.g. "+") map to builtins below
            if head in BUILTINS:
                fn = head
            else:
                if head in env:
                    fn = env[head]
                else:
                    # it's a symbol name that is not found -> error later
                    fn = head
        else:
            fn = self.eval_expr(head, env)

        args = [self.eval_expr(a, env) for a in expr[1:]]

        # builtin functions
        if fn in BUILTINS:
            return BUILTINS[fn](args)

        # closures
        if isinstance(fn, Closure):
            if len(args) != len(fn.params):
                raise RuntimeError("Argument count mismatch")
            call_env = fn.env.new_child({})
            for p, v in zip(fn.params, args):
                call_env[p] = v
            return self.eval_expr(fn.body, call_env)

        raise RuntimeError(f"Unknown function or operator: {fn}")