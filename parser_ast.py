def parse(tokens):
    if not tokens:
        raise Exception("Empty input")

    # EVENT DSL
    if tokens[0][0] == 'WHEN':
        if len(tokens) < 7:
            raise Exception("Invalid event syntax")

        return {
            "type": "event",
            "time": tokens[3][1].strip('"'),
            "message": tokens[6][1].strip('"')
        }

    # PROGRAM DSL
    elif tokens[0][0] in ('LET', 'PRINT'):
        ast = []
        i = 0

        while i < len(tokens):
            if tokens[i][0] == 'LET':
                var = tokens[i+1][1]
                val = tokens[i+3][1]
                ast.append(("assign", var, val))
                i += 5

            elif tokens[i][0] == 'PRINT':
                var = tokens[i+2][1]
                ast.append(("print", var))
                i += 4

            else:
                raise Exception(f"Unexpected token: {tokens[i]}")

        return {
            "type": "program",
            "body": ast
        }

    else:
        raise Exception("Unknown syntax")