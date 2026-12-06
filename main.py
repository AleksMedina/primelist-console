import sys
import primelist

if len(sys.argv) < 3:
    print("Missing parameters", file=sys.stderr)
    sys.exit(1)
try:
    a = int(sys.argv[1])
except ValueError:
    print("A must be an integer", file=sys.stderr)
    sys.exit(2)
try:
    b = int(sys.argv[2])
except ValueError:
    print("B must be an integer", file=sys.stderr)
    sys.exit(2)
if a <= 0 or b <= 0:
    print("A and B must be positive", file=sys.stderr)
    sys.exit(3)
if a > b:
    print("B must not be less than A", file=sys.stderr)
    sys.exit(3)
for n in primelist.prime_list(a, b):
    print(n)
