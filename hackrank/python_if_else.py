import sys

def solve(n):
    if n < 1 or n > 100:
        return "Invalid input"
    if n%2 == 0 and 2 <= n <= 5:
        return "Not Weird"
    elif n%2 == 0 and 6 <= n <= 20:
        return "Weird"
    elif n%2 == 0 and n > 20:
        return "Not Weird"
    elif n%2 != 0:
        return "Weird"

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else int(input().strip())
    print(solve(n))