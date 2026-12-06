import sys
import primelist

if len(sys.argv) < 3:
    print("Missing parameters", file=sys.stderr)
    sys.exit(1)

a = int(sys.argv[1])
b = int(sys.argv[2])
for n in primelist.prime_list(a, b):
    print(n)