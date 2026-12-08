"""Movie model."""


class Movie:  # pylint: disable=too-few-public-methods
    """A movie with a title and a number of available seats."""

    def __init__(self, title, seats):
        self.title = title
        self.available_seats = seats
