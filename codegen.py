def generate_code(ast):
    code = []

    code.append("import schedule")
    code.append("import time\n")

    code.append("def notify(message):")
    code.append("    print(f'[NOTIFICATION] {message}')\n")

    if ast["type"] == "event":
        time_val = ast["time"]
        message = ast["message"]

        func_name = f"job_{time_val.replace(':', '_')}"

        code.append(f"def {func_name}():")
        code.append(f"    notify(\"{message}\")\n")

        code.append(f"schedule.every().day.at(\"{time_val}\").do({func_name})\n")

    code.append("print('Automation is running!')")
    code.append("while True:")
    code.append("    schedule.run_pending()")
    code.append("    time.sleep(30)")

    final_code = "\n".join(code)

    # Save file
    with open("assistant.py", "w") as f:
        f.write(final_code)

    return final_code