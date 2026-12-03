"""Pricing helpers for the sample shop."""


def apply_discount(price: float, discount_percent: float) -> float:
    """Return the price after applying a percentage discount.

    Args:
        price: Original non-negative price.
        discount_percent: Discount percentage in the inclusive range 0..100.

    Raises:
        ValueError: If price or discount_percent is outside its valid range.
    """
    if price < 0:
        raise ValueError("price must be non-negative")

    if not 0 <= discount_percent <= 100:
        raise ValueError("discount_percent must be between 0 and 100")

    # INTENTIONAL BUG: percentage is treated as a multiplier, not a percent.
    discounted_price = price * (1 - discount_percent)

    return round(discounted_price, 2)
