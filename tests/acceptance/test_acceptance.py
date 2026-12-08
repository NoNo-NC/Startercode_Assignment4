"""Acceptance tests written in Given/When/Then style."""

import pytest
from drivers.booking_driver import BookingDriver


@pytest.fixture(name="app")
def app_fixture():
    """Provide a fresh application driver."""
    return BookingDriver()


def test_successful_booking_reduces_seats(app):
    """Rules 1, 2, 4."""
    app.given_a_movie_with_seats(20)
    app.given_a_customer_aged(25)
    app.when_customer_books(2)
    assert app.booking_is_successful()
    assert app.seats_remaining() == 18


def test_customer_books_all_remaining_seats(app):
    """Rules 3, 4."""
    app.given_a_movie_with_seats(5)
    app.given_a_customer_aged(13)
    app.when_customer_books(5)
    assert app.booking_is_successful()
    assert app.seats_remaining() == 0


def test_underage_customer_is_rejected(app):
    """Rule 1."""
    app.given_a_movie_with_seats(20)
    app.given_a_customer_aged(12)
    app.when_customer_books(1)
    assert app.booking_is_rejected()
    assert app.rejection_reason() == "Customer does not meet age requirement"
    assert app.seats_remaining() == 20


def test_zero_tickets_is_rejected(app):
    """Rule 2."""
    app.given_a_movie_with_seats(20)
    app.given_a_customer_aged(30)
    app.when_customer_books(0)
    assert app.booking_is_rejected()
    assert app.rejection_reason() == "Invalid ticket quantity"
    assert app.seats_remaining() == 20


def test_more_tickets_than_available_is_rejected(app):
    """Rule 3."""
    app.given_a_movie_with_seats(3)
    app.given_a_customer_aged(30)
    app.when_customer_books(4)
    assert app.booking_is_rejected()
    assert app.rejection_reason() == "Not enough seats available"
    assert app.seats_remaining() == 3


def test_sold_out_movie_is_rejected(app):
    """Rule 5."""
    app.given_a_movie_with_seats(0)
    app.given_a_customer_aged(30)
    app.when_customer_books(1)
    assert app.booking_is_rejected()
    assert app.rejection_reason() == "Movie sold out"
    assert app.seats_remaining() == 0
