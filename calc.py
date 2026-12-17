def calc(expr):
    
    return expr


def main():
    print("Калькулятор. Введите выражение или 'exit' для выхода.")
    while True:
        expr = input("> ").strip()
        if expr == "exit":
            break
        print(calc(expr))


if __name__ == "__main__":
    main()
