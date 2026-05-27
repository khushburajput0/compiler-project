from flask import Flask, render_template, request
import re

app = Flask(__name__)

# ---------------- TOKENIZER ----------------

TOKENS = [
    ('WHEN', r'WHEN'),
    ('THEN', r'THEN'),
    ('NOTIFY', r'notify'),
    ('STRING', r'"[^"]*"')
]

def tokenize(code):

    tokens = []

    for token_name, pattern in TOKENS:

        matches = re.findall(pattern, code)

        for match in matches:
            tokens.append((token_name, match))

    return tokens


# ---------------- AST ----------------

class ASTNode:

    def __init__(self, value, children=None):

        self.value = value
        self.children = children or []

    def __repr__(self, level=0):

        result = "  " * level + self.value + "\n"

        for child in self.children:
            result += child.__repr__(level + 1)

        return result


def parse(code):

    root = ASTNode("WHEN")

    if "time" in code:
        root.children.append(ASTNode("time"))

    if "notify" in code:
        root.children.append(ASTNode("notify"))

    return root


# ---------------- INTERMEDIATE CODE ----------------
def intermediate_code(code):

    try:

        lines = []

        # WHEN condition
        if "WHEN" in code:

            values = re.findall(r'"(.*?)"', code)

            if len(values) >= 1:
                lines.append(f'T1 = time == "{values[0]}"')

            if len(values) >= 2:
                lines.append(f'CALL notify "{values[1]}"')

        # IF condition
        elif "IF" in code:

            lines.append("CHECK CONDITION")
            lines.append("IF condition TRUE GOTO block")

        # FOR loop
        elif "FOR" in code:

            lines.append("INITIALIZE LOOP")
            lines.append("CHECK LOOP CONDITION")
            lines.append("INCREMENT COUNTER")

        # FUNCTION
        elif "FUNCTION" in code:

            lines.append("FUNCTION START")
            lines.append("ALLOCATE MEMORY")
            lines.append("RETURN")

        else:

            lines.append("Unknown DSL Statement")

        return "\n".join(lines)

    except Exception as e:

        return str(e)


# ---------------- PYTHON CODE GENERATION ----------------

def generate_python(code):

    try:

        # ---------------- WHEN ----------------

        if "WHEN" in code:

            values = re.findall(r'"(.*?)"', code)

            if len(values) >= 2:

                time_value = values[0]
                message = values[1]

                return f'''
if time == "{time_value}":
    print("{message}")
'''

        # ---------------- IF ----------------

        elif "IF" in code:

            return '''
if condition:
    print("Condition True")
'''

        # ---------------- FOR ----------------

        elif "FOR" in code:

            return '''
for i in range(1, 6):
    print("Loop Running")
'''

        # ---------------- FUNCTION ----------------

        elif "FUNCTION" in code:

            return '''
def greet():
    print("Welcome")

greet()
'''

        else:

            return "Unknown DSL Syntax"

    except Exception as e:

        return str(e)

# ---------------- FLASK ----------------

@app.route('/', methods=['GET', 'POST'])

def home():

    tokens = []
    ast = ""
    intermediate = ""
    generated_code = ""
    error = ""
  
    

    if request.method == 'POST':

        code = request.form['code']
        

        try:

            tokens = tokenize(code)

            ast = parse(code)

            intermediate = intermediate_code(code)

            generated_code = generate_python(code)

        except Exception as e:

            error = str(e)

    return render_template(
        'index.html',
        tokens=tokens,
        ast=ast,
        intermediate=intermediate,
        generated_code=generated_code,
     
        error=error
    )


if __name__ == '__main__':
    app.run(debug=True)