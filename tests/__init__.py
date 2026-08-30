import unittest
from unittest.mock import patch

from utils.decorators import log_execution_time


class TestLogExecutionTime(unittest.TestCase):

    @patch("utils.decorators.time.perf_counter")
    def test_decorator_returns_function_result(self, mock_perf_counter):
        mock_perf_counter.side_effect = [1.0, 1.5]

        @log_execution_time
        def add_numbers(a, b):
            return a + b

        result = add_numbers(2, 3)

        self.assertEqual(result, 5)
        self.assertEqual(mock_perf_counter.call_count, 2)

    @patch("utils.decorators.time.perf_counter")
    def test_decorator_logs_function_name_and_execution_time(
        self, mock_perf_counter
    ):
        mock_perf_counter.side_effect = [10.0, 12.5]

        @log_execution_time
        def greet():
            return "Hello"

        with patch("builtins.print") as mock_print:
            greet()

        mock_print.assert_called_once_with(
            "greet executed in 2.500000 seconds"
        )


if __name__ == "__main__":
    unittest.main()