import pytest
import sys
import os

# Add parent directory to path to import python_if_else
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

@pytest.mark.parametrize("input_val,expected", [
    (1, 'Weird'),
    (3, 'Weird'),
    (2, 'Not Weird'),
    (4, 'Not Weird'),
    (6, 'Weird'),
    (12, 'Weird'),
    (22, 'Not Weird'),
])
def test_python_if_else(input_val, expected):
    """Test python_if_else solve function"""
    import python_if_else
    assert python_if_else.solve(input_val) == expected