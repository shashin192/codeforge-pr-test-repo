import pytest

from src.shop.pricing import apply_discount


@pytest.mark.parametrize(
    ("price", "discount_percent", "expected"),
    [
        (100.00, 10, 90.00),
        (80.00, 25, 60.00),
        (49.99, 0, 49.99),
        (200.00, 100, 0.00),
        (19.95, 12.5, 17.46),
    ],
)
def test_apply_discount_calculates_percentage_correctly(
    price, discount_percent, expected
):
    assert apply_discount(price, discount_percent) == expected


def test_negative_price_is_rejected():
    with pytest.raises(ValueError, match="price"):
        apply_discount(-1, 10)


@pytest.mark.parametrize("discount", [-0.01, 100.01])
def test_discount_outside_range_is_rejected(discount):
    with pytest.raises(ValueError, match="discount_percent"):
        apply_discount(100, discount)
