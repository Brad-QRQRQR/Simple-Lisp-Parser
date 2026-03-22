from lark import Token, Transformer

class ToPy(Transformer):
    def PLUS(self, tok: Token):
        return str(tok)
    
    def MINUS(self, tok: Token):
        return str(tok)
    
    def MULTIPLY(self, tok: Token):
        return str(tok)

    def DEVIDE(self, tok: Token):
        return str(tok)
    
    def MOD(self, tok: Token):
        return str(tok)
    
    def GT(self, tok: Token):
        return str(tok)
    
    def LT(self, tok: Token):
        return str(tok)
    
    def EQ(self, tok: Token):
        return str(tok)
    
    def AND(self, tok: Token):
        return str(tok)
    
    def OR(self, tok: Token):
        return str(tok)
    
    def NOT(self, tok: Token):
        return str(tok)
    
    def PRINTNUM(self, tok: Token):
        return str(tok)
    
    def PRINTBOOL(self, tok: Token):
        return str(tok)
    
    def DEFINE(self, tok: Token):
        return str(tok)
    
    def IF(self, tok: Token):
        return str(tok)
    
    def ID(self, tok: Token):
        return str(tok)
    
    def BOOL(self, tok: Token):
        return str(tok) == "#t"
    
    def NUMBER(self, tok: Token):
        return int(tok)
    
    def start(self, items):
        return items

    def list(self, items):
        return items[1:-1]

    def print_stmt(self, items):
        # print(items)
        return ["__print"] + items[1:-1]

    def define_stmt(self, items):
        return ["__define"] + items[2:-1]

    