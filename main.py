import sys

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
    #print(tree)
    #print()
    if not tree:
        return
    # run on python
    tree = ToPy().transform(tree)
    #print(tree)
    #print()
    runner = MiniLispInterpretor()
    try:
        runner.eval_program(tree)
    except Exception as e:
        print("syntax error", e)

if __name__ == "__main__":
    main()
    