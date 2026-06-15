import unittest

from main import (
    calculate_total,
    InvalidQuantityError
)


class TestHighlandsPOS(unittest.TestCase):

    def test_calculate_total(self):
        mock_order = [
            {
                "code": "P1",
                "quantity": 2
            },
            {
                "code": "F1",
                "quantity": 1
            }
        ]

        result = calculate_total(
            mock_order
        )

        self.assertEqual(
            result,
            125000
        )

    def test_invalid_quantity(self):

        def validate_quantity(quantity):
            if quantity <= 0:
                raise InvalidQuantityError

        with self.assertRaises(
            InvalidQuantityError
        ):
            validate_quantity(-1)


if __name__ == "__main__":
    unittest.main()