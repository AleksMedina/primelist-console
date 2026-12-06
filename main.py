import sys
import primelist

try:
    if len(sys.argv) < 3:
        raise IndexError("Отсутствуют параметры")
    try:
        a = int(sys.argv[1])
    except ValueError:
        raise TypeError("A должно быть целым числом")
    try:
        b = int(sys.argv[2])
    except ValueError:
        raise TypeError("B должно быть целым числом")
    if a <= 0 or b <= 0:
        raise ValueError("A и B должны быть положительными")
    if a > b:
        raise ValueError("B должно быть не меньше A")
    for n in primelist.prime_list(a, b):
        print(n)
except Exception as e:
    print(e, file=sys.stderr)
    sys.exit(1)
