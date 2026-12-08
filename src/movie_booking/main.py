"""Console entry point for the movie booking system."""

from movie_booking.movie import Movie
from movie_booking.customer import Customer
from movie_booking.booking_system import BookingSystem


def main():
    """Run a demonstration booking and print the result."""
    movie = Movie("The Batman", 20)
    customer = Customer("John", 25)
    result = BookingSystem().book_ticket(customer, movie, 2)
    print(f"Movie: {movie.title}")
    print(f"Customer: {customer.name} (age {customer.age})")
    print(f"Result: {result['message']}")
    print(f"Seats remaining: {movie.available_seats}")


if __name__ == "__main__":
    main()
