import re

def validate(ast):
    errors = []

    for rule in ast.children:
        trigger = rule.children[0]
        action  = rule.children[1]

        time_val = trigger.children[0].value
        if not re.match(r'^\d{2}:\d{2}$', time_val):
            errors.append(f'Invalid time format: "{time_val}". Use HH:MM')

        message = action.children[0].value
        if not message.strip():
            errors.append('Notification message cannot be empty')

    if errors:
        for e in errors:
            print(f'[Semantic Error] {e}')
        raise Exception('Semantic analysis failed!')
    else:
        print('[Semantic Analysis] All rules are valid! ✓')