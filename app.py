"""Nonnegative decimal integers.

Run python app.py --demo or python app.py < input.txt
Example input:
10 255
"""
import sys


EXAMPLE = "10 255"


def require(condition):
    if not condition:
        raise ValueError("Check input range or format")


def report(raw):
    require(raw.strip())
    words = raw.split()
    print("Decimal | Binary | Octal | Hex | Bits")
    for token in words:
        n = int(token)
        require(n >= 0)
        print(n, format(n,"b"), format(n,"o"), format(n,"X"), max(1,n.bit_length()), sep=" | ")


if __name__ == "__main__":
    if sys.argv[1:] == ["--help"]:
        print(__doc__)
    else:
        try:
            report(EXAMPLE if sys.argv[1:] == ["--demo"] else sys.stdin.read())
        except (ValueError, ArithmeticError, IndexError, RecursionError):
            sys.exit("Invalid input. Run python app.py --help for an example.")
