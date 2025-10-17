from decimal import Decimal
from datetime import date
from unittest.mock import patch 

from checkout import calculate_total_using_api
import tax_api

# --- Test 1: Patch the dependency to return a known tax rate ---
@patch("tax_api.get_tax_rate")  # patch the function where it is imported from
def test_total_with_mocked_tax_rate(mock_get_rate):
    mock_get_rate.return_value = Decimal("0.085")  # 8.5% tax

    cart = [{"price": Decimal("12.99"), "qty": 1},
            {"price": Decimal("7.50"), "qty": 2}]
    # subtotal = 27.99
    # total = 27.99 * 1.085 = 30.78915 -> rounds to 30.79

    total = calculate_total_using_api(
        cart=cart, state="TX", coupon=None, as_of_date=date(2025, 10, 16)
    )

    assert total == Decimal("30.79")
    mock_get_rate.assert_called_once_with("TX")  # verify interaction

# --- Test 2: Mock a failure path using side_effect ---
@patch("tax_api.get_tax_rate")
def test_when_api_errors_the_exception_bubbles(mock_get_rate):
    mock_get_rate.side_effect = RuntimeError("Service down")

    cart = [{"price": Decimal("10.00"), "qty": 2}]
    # calculate_total_using_api will call tax_api.get_tax_rate -> raises

    try:
        calculate_total_using_api(cart, "CA", None, date(2025, 10, 16))
        assert False, "Expected an exception"
    except RuntimeError as exc:
        assert "Service down" in str(exc)

# --- Test 3: Same idea using pytest's monkeypatch (alternative style) ---
def test_with_pytest_monkeypatch(monkeypatch):
    def fake_rate(_state):
        return Decimal("0.0875")  # 8.75%
    monkeypatch.setattr("tax_api.get_tax_rate", fake_rate)

    cart = [{"price": Decimal("10.00"), "qty": 2}, {"price": Decimal("5.00"), "qty": 1}]
    # subtotal = 25.00; total = 25 * 1.0875 = 27.1875 -> 27.19

    total = calculate_total_using_api(cart, "CA", None, date(2025, 10, 16))
    assert total == Decimal("27.19")
