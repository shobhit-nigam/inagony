from decimal import Decimal

def get_tax_rate(state: str) -> Decimal:
    """
    Imagibe this calls an external service or database
    we deliberately DO NOT implement it here
    we expect tests will mock it
    """
    raise RuntimeError("Real tax service not available in tests")