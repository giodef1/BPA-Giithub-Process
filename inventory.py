# Inventory stock reservation management
def reserve_stock(available, requested):
    if available < 0:
        raise ValueError("Invalid stock")

    if requested <= 0:
        raise ValueError("Invalid quantity")

    if requested > available:
        raise ValueError("Insufficient stock")

    return available - requested
