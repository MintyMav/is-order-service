# Модуль расчета стоимости заказа ИС "OrderService" (Версия 1.3.0)

VAT_RATE = 0.20  # НДС 20%

def calculate_order_total(order: dict) -> float:
    items = order.get("items", [])
    if not items:
        return 0.0

    subtotal = 0.0
    for item in items:
        price = item["price"]
        qty = item["qty"]
        if price < 0 or qty < 0:
            raise ValueError("Цена и количество товара не могут быть отрицательными")
        subtotal += price * qty

    discount = 0.0
    if subtotal > 5000:
        discount += subtotal * 0.10
    if order.get("promo") == "PROMO2026" and subtotal >= 10000:
        discount += subtotal * 0.15

    total_with_vat = (subtotal - discount) * (1 + VAT_RATE)
    return round(total_with_vat, 2)
