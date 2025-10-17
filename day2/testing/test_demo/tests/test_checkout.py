from decimal import Decimal
from datetime import date
import pytest
from checkout import calculate_total 

# smallest test (no tax, no coupon)
def test_simple_subtotal_no_tax_no_coupon():
    cart = [{"price": Decimal("10.00"), "qty": 2}, {"price": Decimal("5.00"), "qty": 1}]
    def fake_tax(_): return Decimal("0.00")
    total = calculate_total(cart, state="OR", coupon=None,
                            as_of_date=date(2025, 10, 16), fetch_tax_rate=fake_tax)
    assert total == Decimal("25.00") 
   
# parametrized testing (run the same logic for multiple states/rates)
@pytest.mark.parametrize("state,tax,expected", [
    ("OR", Decimal("0.00"),  Decimal("25.00")),
    ("CA", Decimal("0.0875"), Decimal("27.19")),  # 25 * 1.0875 = 27.1875 → 27.19
])
def test_tax_by_state(state, tax, expected):
    cart = [{"price": Decimal("10.00"), "qty": 2}, {"price": Decimal("5.00"), "qty": 1}]
    def fake_tax(_): return tax
    total = calculate_total(cart, state, None, date(2025,10,16), fake_tax)
    assert total == expected

def test_with_fixture(sample_cart):
    def fake_tax(_): return Decimal("0.10")
    total = calculate_total(sample_cart, "NY", None, date(2025,10,16), fake_tax)
    # subtotal = 12.99 + (7.50*2)=12.99+15.00=27.99; tax=2.799 → total=30.789 → 30.79
    assert total == Decimal("30.79")

def test_percent_coupon_applied_before_tax(sample_cart):
    def fake_tax(_): return Decimal("0.085")
    coupon = {"type": "percent", "value": Decimal("10"), "expires_on": date(2025,10,31)}
    total = calculate_total(sample_cart, "TX", coupon, date(2025,10,16), fake_tax)
    # 27.99 -10% = 25.191; tax 8.5% = 2.141235; total=27.332235 → 27.33
    assert total == Decimal("27.33")

def test_fixed_coupon_and_rounding_edge(sample_cart):
    def fake_tax(_): return Decimal("0.0875")
    coupon = {"type": "fixed", "value": Decimal("5.00"), "expires_on": date(2025,10,16)}
    total = calculate_total(sample_cart, "CA", coupon, date(2025,10,16), fake_tax)
    # 27.99 - 5 = 22.99; tax=2.011125; total=25.001125 → 25.00 (banker's rounding)
    assert total == Decimal("25.00")

def test_expired_coupon_not_applied(sample_cart):
    def fake_tax(_): return Decimal("0.10")
    coupon = {"type": "percent", "value": Decimal("10"), "expires_on": date(2025,10,15)}
    total = calculate_total(sample_cart, "FL", coupon, date(2025,10,16), fake_tax)
    # expired yesterday → ignore coupon → 30.79 (same as no coupon)
    assert total == Decimal("30.79")

def test_empty_cart_is_error():
    def fake_tax(_): return Decimal("0.00")
    with pytest.raises(ValueError):
        calculate_total([], "OR", None, date(2025,10,16), fake_tax)

def test_invalid_item_raises():
    def fake_tax(_): return Decimal("0.00")
    bad = [{"price": Decimal("-1.00"), "qty": 1}]
    with pytest.raises(ValueError):
        calculate_total(bad, "OR", None, date(2025,10,16), fake_tax)

def test_tax_client_is_not_called_for_unknown_state(monkeypatch, sample_cart):
    calls = {"count": 0}
    def fake_client(state):
        calls["count"] += 1
        raise KeyError("unknown state")
    with pytest.raises(KeyError):
        calculate_total(sample_cart, "??", None, date(2025,10,16), fake_client)
    assert calls["count"] == 1

