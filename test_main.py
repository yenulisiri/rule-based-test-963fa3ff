import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys
from main import Calculator, CalculatorUI


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add(self):
        result = self.calculator.add(5.0, 3.0)
        self.assertEqual(result, 8.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_subtract(self):
        result = self.calculator.subtract(5.0, 3.0)
        self.assertEqual(result, 2.0)
        self.assertEqual(self.calculator.getResult(), 2.0)

    def test_multiply(self):
        result = self.calculator.multiply(5.0, 3.0)
        self.assertEqual(result, 15.0)
        self.assertEqual(self.calculator.getResult(), 15.0)

    def test_divide(self):
        result = self.calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Error: Cannot divide by zero.")

    def test_getResult(self):
        self.calculator.add(5.0, 3.0)
        self.assertEqual(self.calculator.getResult(), 8.0)

    def test_clear(self):
        self.calculator.add(5.0, 3.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)
        self.mocked_input = MagicMock()
        self.ui.getNumberInput = self.mocked_input
        self.mocked_calculator_add = MagicMock()
        self.mocked_calculator_subtract = MagicMock()
        self.mocked_calculator_multiply = MagicMock()
        self.mocked_calculator_divide = MagicMock()
        self.mocked_calculator_clear = MagicMock()

        self.calculator.add = self.mocked_calculator_add
        self.calculator.subtract = self.mocked_calculator_subtract
        self.calculator.multiply = self.mocked_calculator_multiply
        self.calculator.divide = self.mocked_calculator_divide
        self.calculator.clear = self.mocked_calculator_clear

    @patch('builtins.input', side_effect=['6'])
    @patch('builtins.print')
    def test_start_exit(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("Exiting calculator. Goodbye!")

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_start_add(self, mock_print, mock_input):
        self.ui.start()
        self.assertEqual(mock_input.call_count, 4)

    def test_showMenu(self):
        with patch('sys.stdout', new_callable=StringIO) as stdout:
            self.ui.showMenu()
            self.assertIn("--- Calculator Menu ---", stdout.getvalue())
            self.assertIn("1. Addition", stdout.getvalue())
            self.assertIn("6. Exit", stdout.getvalue())

    def test_getNumberInput_valid(self):
        self.mocked_input.return_value = 5.0
        result = self.ui.getNumberInput("Enter a number: ")
        self.assertEqual(result, 5.0)

    @patch('builtins.input', side_effect=['invalid', '5.0'])
    @patch('builtins.print')
    def test_getNumberInput_invalid(self, mock_print, mock_input):
        self.mocked_input.side_effect = ['invalid', '5.0']
        with patch('sys.stdout', new_callable=StringIO) as stdout:
            self.ui.getNumberInput("Enter a number: ")
            self.assertIn("Invalid input. Please enter a valid floating-point number.", stdout.getvalue())

    @patch('builtins.input', side_effect=['1', '5', '3'])
    @patch('builtins.print')
    def test_performCalculation_add(self, mock_print, mock_input):
        self.mocked_input.side_effect = [5.0, 3.0]
        self.ui.performCalculation('1')
        self.mocked_calculator_add.assert_called_with(5.0, 3.0)

    @patch('builtins.input', side_effect=['2', '5', '3'])
    @patch('builtins.print')
    def test_performCalculation_subtract(self, mock_print, mock_input):
        self.mocked_input.side_effect = [5.0, 3.0]
        self.ui.performCalculation('2')
        self.mocked_calculator_subtract.assert_called_with(5.0, 3.0)

    @patch('builtins.input', side_effect=['3', '5', '3'])
    @patch('builtins.print')
    def test_performCalculation_multiply(self, mock_print, mock_input):
        self.mocked_input.side_effect = [5.0, 3.0]
        self.ui.performCalculation('3')
        self.mocked_calculator_multiply.assert_called_with(5.0, 3.0)

    @patch('builtins.input', side_effect=['4', '10', '2'])
    @patch('builtins.print')
    def test_performCalculation_divide(self, mock_print, mock_input):
        self.mocked_input.side_effect = [10.0, 2.0]
        self.ui.performCalculation('4')
        self.mocked_calculator_divide.assert_called_with(10.0, 2.0)

    @patch('builtins.print')
    def test_performCalculation_clear(self, mock_print):
        self.ui.performCalculation('5')
        self.mocked_calculator_clear.assert_called_once()

    @patch('builtins.input', side_effect=['4', '10', '0'])
    @patch('builtins.print')
    def test_performCalculation_divide_by_zero(self, mock_print, mock_input):
        self.mocked_input.side_effect = [10.0, 0.0]
        with patch('sys.stdout', new_callable=StringIO) as stdout:
            self.ui.performCalculation('4')
            self.assertIn("Operation failed: Error: Cannot divide by zero.", stdout.getvalue())

    @patch('builtins.input', side_effect=['7', '1', '1'])
    @patch('builtins.print')
    def test_performCalculation_invalid_choice(self, mock_print, mock_input):
        self.ui.performCalculation('7')
        mock_print.assert_called_with("Invalid operation choice.")

if __name__ == '__main__':
    unittest.main()