import pytest

from dispatch.pricing import quote_cents


def test_quote_is_integer_cents():
    assert isinstance(quote_cents(10, 100), int)


def test_express_doubles_before_surcharge():
    assert quote_cents(10, 100, express=True) > quote_cents(10, 100)


def test_rejects_non_positive_weight():
    with pytest.raises(ValueError):
        quote_cents(0, 10)
