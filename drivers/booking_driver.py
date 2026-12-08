"""Application Driver: business-language access to the booking system."""

from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


class BookingDriver:
    """Hides domain classes behind business-intent operations."""

    def __init__(self):
        self._system = BookingSystem()
        self._movie = None
        self._customer = None
        self._result = None

    def given_a_movie_with_seats(self, seats, title="The Batman"):
        """Create a movie with the given number of available seats."""
        self._movie = Movie(title, seats)

    def given_a_customer_aged(self, age, name="John"):
        """Create a customer of the given age."""
        self._customer = Customer(name, age)

    def when_customer_books(self, tickets):
        """Attempt to book the given number of tickets."""
        self._result = self._system.book_ticket(
            self._customer, self._movie, tickets)

    def booking_is_successful(self):
        """Return True if the last booking succeeded."""
        return self._result["success"] is True

    def booking_is_rejected(self):
        """Return True if the last booking was rejected."""
        return self._result["success"] is False

    def rejection_reason(self):
        """Return the message of the last booking."""
        return self._result["message"]

    def seats_remaining(self):
        """Return the number of seats still available."""
        return self._movie.available_seats
