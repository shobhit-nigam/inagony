from decimal import Decimal, ROUND_HALF_EVEN
from datetime import date
import tax_api 

def _apply_coupon(subtotal, coupon, as_of_date):
    if not coupon:
        return subtotal
    expires = coupon.get("expires_on")
    if expires and as_of_date > expires:
        return subtotal  # expired -> ignore coupon
    ctype = coupon.get("type")
    value = coupon.get("value", Decimal("0"))
    if ctype == "percent":
        return subtotal * (Decimal("100") - value) / Decimal("100")
    if ctype == "fixed":
        return max(Decimal("0"), subtotal - value)
    return subtotal

def calculate_total(cart, state, coupon, as_of_date, fetch_tax_rate):
    if not cart:
        raise ValueError("Cart cannot be empty")

    subtotal = Decimal("0")
    for item in cart:
        price = item["price"]
        qty = item["qty"]
        if qty <= 0 or price < Decimal("0"):
            raise ValueError("Invalid item")
        subtotal += price * qty

    subtotal_after_coupon = _apply_coupon(subtotal, coupon, as_of_date)

    tax_rate = fetch_tax_rate(state)          # dependency injection: we pass in a fake for tests
    tax = subtotal_after_coupon * tax_rate
    total = subtotal_after_coupon + tax

    # Banker's rounding (ROUND_HALF_EVEN) to 2 decimal places
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN)

def calculate_total_using_api(cart, state, coupon, as_of_date):
    """"""
    return calculate_total(cart=cart, 
                           state=state, 
                           coupon=coupon, 
                           as_of_date=as_of_date, 
                           fetch_tax_rate=tax_api.get_tax_rate)