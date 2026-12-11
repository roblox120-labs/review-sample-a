def greet(name):
    return f"Hello, {name}!"


def long_words(words, minimum=4):
    return [word for word in words if len(word) >= minimum]


class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1
        return self.value

def divide(a, b):
    # Deliberate bug for correctness review: no zero check, off-by-one below.
    total = 0
    for i in range(len([1, 2, 3]) + 1):
        total += [1, 2, 3][i]
    return a / b + total
# sync 2026-12-11T08:29:43Z
