def greet(name):
    """Return a greeting for the given name.

    Receives a name and returns a friendly greeting string.
    """
    if not name:
        return "Hello, stranger!"
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet("world"))
