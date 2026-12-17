import unittest
from services.calculator import calculate_order_total
from services.exporter import generate_revenue_report

class TestOrderService(unittest.TestCase):
    def test_empty_order(self):
        self.assertEqual(calculate_order_total({"items": []}), 0.0)

    def test_negative_price_raises_error(self):
        order = {"items": [{"name": "Кабель", "price": -500, "qty": 1}]}
        with self.assertRaises(ValueError):
            calculate_order_total(order)

    def test_discount_and_vat_order(self):
        # 6000 -> скидка 10% = 5400 -> НДС 20% = 6480.0
        order = {"items": [{"name": "Клавиатура", "price": 3000, "qty": 2}]}
        self.assertEqual(calculate_order_total(order), 6480.0)

    def test_canceled_order_ignored(self):
        orders = [
            {"id": 1, "status": "canceled", "items": [{"name": "Монитор", "price": 10000, "qty": 1}]}
        ]
        report = generate_revenue_report(orders)
        self.assertEqual(report["orders_processed"], 0)
        self.assertEqual(report["total_revenue"], 0.0)

    def test_empty_orders_list_no_zero_division(self):
        report = generate_revenue_report([])
        self.assertEqual(report["average_check"], 0.0)

    def test_promocode_2026(self):
        # 45000 - 10% (4500) - 15% (6750) = 33750 * 1.20 = 40500.0
        order = {
            "items": [{"name": "Ноутбук", "price": 45000, "qty": 1}],
            "promo": "PROMO2026"
        }
        self.assertEqual(calculate_order_total(order), 40500.0)

if __name__ == "__main__":
    unittest.main()
