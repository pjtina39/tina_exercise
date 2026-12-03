"""
The provided code stub reads two integers from STDIN, a and b. Add code to print three lines where:
1. The first line contains the sum of the two numbers.
2. The second line contains the difference of the two numbers (first - second).
3. The third line contains the product of the two numbers.
Example
a = 3
b = 5
print the following:
8
-2
15
Input Format
The first line contains the first integer, a. The second line contains the second integer, b.
Constraints
1 <= a <= 10^10
1 <= b <= 10^10
"""

def arithmetic_operator(a,b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b
    return addition, subtraction, multiplication #return a tuple

if __name__ == '__main__': 
    response = arithmetic_operator(int(input()), int(input()))
    print(response)
# uv run python script then add argument (input values) in terminal one by one
# test can't see this part so we need to return the values instead of print them, then we can test the function with pytest.