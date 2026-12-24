import sys

from discount import apply_discount

if len(sys.argv) != 3:
    sys.exit("usage: python main.py PRICE PERCENT")
print(apply_discount(float(sys.argv[1]), float(sys.argv[2])))
