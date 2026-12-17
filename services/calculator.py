# Модуль расчета стоимости заказа ИС "OrderService" (Версия 1.3.0)

VAT_RATE = 0.20  # НДС 20%

def calculate_order_total(order: dict) -> float:
    items = order.get("items", [])
    subtotal = 0.0
    for item in items:
        subtotal += item["price"] * item["qty"]

    discount = 0.0
    if subtotal > 5000:
        discount += subtotal * 0.10
    if order.get("promo") == "PROMO2026" and subtotal >= 10000:
        discount += subtotal * 0.15

    total_with_vat = (subtotal - discount) * (1 + VAT_RATE)
    return round(total_with_vat, 2)
