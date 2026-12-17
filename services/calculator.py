# Модуль расчета стоимости заказа ИС "OrderService" (Версия 1.2.1)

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

    # Сначала скидка 10% (если сумма > 5000 руб.)
    if subtotal > 5000:
        subtotal = subtotal * 0.90

    # Затем НДС 20% на сумму со скидкой
    total_with_vat = subtotal * (1 + VAT_RATE)
    return round(total_with_vat, 2)
