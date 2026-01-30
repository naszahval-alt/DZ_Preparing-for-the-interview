class Stack:
    def __init__(self):
        self._items = []

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Стек пуст, операция pop невозможна")
        return self._items.pop()

    def peek(self):
        if self.is_empty():
            raise IndexError("Стек пуст, операция peek невозможна")
        return self._items[-1]

    def size(self):
        return len(self._items)


def balancing_the_brackets(staples: str) -> str:
    stack = Stack()
    pairs = {')': '(', ']': '[', '}': '{'}
    for symbol in staples:
        if symbol in '([{':
            stack.push(symbol)
        elif symbol in ')]}':
            if stack.is_empty():
                return "Несбалансированно"
            if stack.peek() == pairs[symbol]:
                stack.pop()
            else:
                return "Несбалансированно"
    return "Сбалансированно" if stack.is_empty() else "Несбалансированно"


if __name__ == "__main__":
    test_cases = [
        "(((([{}]))))",
        "[([])((([[[]]])))]{()}",
        "{{[()]}}",
        "}{",
        "{{[(])]}}",
        "[[{())}]"
    ]

    for case in test_cases:
        print(f"{case} -> {balancing_the_brackets(case)}")
