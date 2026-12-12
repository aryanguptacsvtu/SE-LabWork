import unittest
from unittest.mock import Mock
from payment import OrderService

class TestOrderService(unittest.TestCase):

    def test_checkout_success(self):
        mock_gateway = Mock()                     # create mock dependency
        mock_gateway.charge.return_value = "PAID"  # define fake behavior

        service = OrderService(mock_gateway)       # inject mock
        result = service.checkout(100)

        self.assertEqual(result, "Order successful: PAID")
        mock_gateway.charge.assert_called_once_with(100)


    def test_checkout_invalid_amount(self):
        mock_gateway = Mock()
        service = OrderService(mock_gateway)

        result = service.checkout(-5)

        self.assertEqual(result, "Invalid amount")
        mock_gateway.charge.assert_not_called()

if __name__ == "__main__":
    unittest.main()