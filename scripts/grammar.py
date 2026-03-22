# rule definition
GRAMMAR = r"""
PLUS: "+"
MINUS: "-"
MULTIPLY: "*"
DIVIDE: "/"
MOD: "mod"
GT: ">"
LT: "<"
EQ: "="
AND: "and"
OR: "or"
MOT: "not"
LP: "("
RP: ")"

PRINTNUM: "print-num"
PRINTBOOL: "print-bool"
DEFINE: "define"
IF: "if"
ID: /[a-z][a-z0-9-]*/
BOOL: "#t" | "#f"
NUMBER: /-?(?:[1-9][0-9]*|0)/

start: stmt+

?stmt: expr
    | print_stmt
    | define_stmt
    | if_stmt

print_stmt: LP PRINTNUM expr RP
    | LP PRINTBOOL expr RP

define_stmt: LP DEFINE ID expr RP

if_stmt: LP IF expr expr expr RP

?expr: atom
    | list

list: LP expr* RP

?atom: PLUS
    | MINUS
    | MULTIPLY
    | DIVIDE
    | MOD
    | GT
    | LT
    | EQ
    | AND
    | OR
    | MOT
    | ID
    | NUMBER
    | BOOL

%ignore /[ \t\n\r]+/
"""