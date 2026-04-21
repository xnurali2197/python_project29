class IteratorClass:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.data):
            value = self.data[self.index]
            self.index += 1
            return value
        else:
            raise StopIteration


class CustomIterator:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def next(self):
        if self.index < len(self.data):
            value = self.data[self.index]
            self.index += 1
            return value
        else:
            raise StopIteration


def custom_iterator(data):
    index = 0
    while index < len(data):
        yield data[index]
        index += 1


def main():
    data = [1, 2, 3, 4, 5]
    iterator = IteratorClass(data)
    for value in iterator:
        print(value)

    data = [1, 2, 3, 4, 5]
    custom = CustomIterator(data)
    while True:
        try:
            print(custom.next())
        except StopIteration:
            break

    data = [1, 2, 3, 4, 5]
    for value in custom_iterator(data):
        print(value)


if __name__ == "__main__":
    main()

class FibonacciIterator:
    def __init__(self, max_value):
        self.max_value = max_value
        self.a = 0
        self.b = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.a > self.max_value:
            raise StopIteration
        value = self.a
        self.a, self.b = self.b, self.a + self.b
        return value


class PrimeIterator:
    def __init__(self, max_value):
        self.max_value = max_value
        self.current = 2

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.max_value:
            raise StopIteration
        is_prime = True
        for i in range(2, int(self.current ** 0.5) + 1):
            if self.current % i == 0:
                is_prime = False
                break
        value = self.current
        self.current += 1
        if is_prime:
            return value
        else:
            return self.__next__()

def generator_function():
    yield 1
    yield 2
    yield 3

def generator_function_with_loop():
    for i in range(10):
        yield i

def generator_expression(data):
    return (x for x in data)

def generator_function_with_condition():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5

def generator_function_with_nested_loop():
    for i in range(5):
        for j in range(3):
            yield i, j 

def main2():
    data = [1, 2, 3, 4, 5]
    for value in generator_expression(data):
        print(value)

    for value in generator_function():
        print(value)

    for value in generator_function_with_loop():
        print(value)

    for value in generator_function_with_condition():
        print(value)

    for value in generator_function_with_nested_loop():
        print(value)

if __name__ == "__main__":
    main()
    main2()