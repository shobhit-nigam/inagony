import pytest
from decimal import Decimal

@pytest.fixture
def sample_cart():
    return [
        {"price": Decimal("12.99"), "qty": 1},
        {"price": Decimal("7.50"), "qty": 2},
    ]
