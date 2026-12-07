from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


class BookingDriver:
    """Application Driver: exprime l'intention métier, cache les classes internes."""

    def __init__(self):
        self._system = BookingSystem()
        self._movie = None
        self._customer = None
        self._result = None

    def given_a_movie_with_seats(self, seats, title="The Batman"):
        self._movie = Movie(title, seats)

    def given_a_customer_aged(self, age, name="John"):
        self._customer = Customer(name, age)

    def when_customer_books(self, tickets):
        self._result = self._system.book_ticket(self._customer, self._movie, tickets)

    def booking_is_successful(self):
        return self._result["success"] is True

    def booking_is_rejected(self):
        return self._result["success"] is False

    def rejection_reason(self):
        return self._result["message"]

    def seats_remaining(self):
        return self._movie.available_seats