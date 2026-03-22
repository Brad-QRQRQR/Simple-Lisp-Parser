# Mini Lisp Intepreter

## Environment
```
python 3.13+
lark 1.3.1+
```

## How to Use
We can import GRAMMAR, MiniLispInterpretor, and ToPy from the self-written module scripts,
and use GRAMMAR and Lark to complete parsing stage.

Then use ToPy to change the AST to preferrable format for self-created MiniLispInterpretor,
then we can call .eval_program() method of MiniLispInterpretor to run the lisp code.

```python
from lark import Lark, Tree
from scripts import GRAMMAR, MiniLispInterpretor, ToPy

def parse(code: str) -> Tree | None:
    parser = Lark(GRAMMAR, start="start", parser="lalr", propagate_positions=True)
    try:
        tree = parser.parse(code)
        return tree
    except Exception as e:
        print("syntax error:", e)
        return None

def main():
    # input code
    code = sys.stdin.read()
    # parse
    tree = parse(code)
    print(tree)
    print()
    if not tree:
        return
    # run on python
    tree = ToPy().transform(tree)
    print(tree)
    print()
    runner = MiniLispInterpretor()
    try:
        runner.eval_program(tree)
    except Exception as e:
        print(e)
```