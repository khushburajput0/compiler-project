import re

TOKEN_SPEC = [
    # 🔹 Event DSL
    ('WHEN',     r'\bWHEN\b'),
    ('THEN',     r'\bTHEN\b'),
    ('TIME',     r'\btime\b'),
    ('IS',       r'\bis\b'),
    ('NOTIFY',   r'\bnotify\b'),

    # 🔹 Programming DSL
    ('LET',      r'\blet\b'),
    ('PRINT',    r'\bprint\b'),
    ('NUMBER',   r'\d+'),
    ('EQUAL',    r'='),
    ('PLUS',     r'\+'),
    ('SEMICOLON', r';'),
    ('LPAREN',   r'\('),
    ('RPAREN',   r'\)'),

    # 🔹 Common (ONLY ONCE!)
    ('STRING',   r'"[^"]*"'),
    ('IDENTIFIER', r'[a-zA-Z_][a-zA-Z0-9_]*'),

    ('SKIP',     r'[ \t\n]+'),
    ('MISMATCH', r'.'),
]

def tokenize(code):
    tokens = []
    pattern = '|'.join(f'(?P<{name}>{regex})' for name, regex in TOKEN_SPEC)
    for mo in re.finditer(pattern, code):
        kind = mo.lastgroup
        value = mo.group()
        if kind == 'SKIP':
            continue
        elif kind == 'MISMATCH':
            raise SyntaxError(f'Unexpected character: {value}')
        else:
            tokens.append((kind, value))
    return tokens