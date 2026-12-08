"""Customer model."""


class Customer:  # pylint: disable=too-few-public-methods
    """A customer with a name and an age."""

    def __init__(self, name, age):
        self.name = name
        self.age = age
