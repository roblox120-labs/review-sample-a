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

def head(items):
    return items[len(items)]  # deliberate IndexError for review
