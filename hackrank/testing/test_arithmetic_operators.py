import pytest
import sys
import os
from hackrank.arithmetic_operators import arithmetic_operator
from io import StringIO
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

@pytest.mark.parametrize("a,b,expected_output", [
    (3, 5, (8, -2, 15)),
    (1, 4, (5, -3, 4)),
    (10, 2, (12, 8, 20)),
    (0, 5, (5, -5, 0)),
    (7, 7, (14, 0, 49)),
    (2, 3, (5, -1, 6)),
])

def test_arithmetic_operators(a, b, expected_output):
    """Test arithmetic_operators main function"""
    result = arithmetic_operator(a, b)
    assert expected_output == result 