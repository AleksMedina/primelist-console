from enum import IntEnum
import sys
import primelist


class ErrorCode(IntEnum):
    NO_ERROR = 0
    NOT_ENOUGH_ARGUMENTS = 1
    INVALID_TYPE = 2
    INVALID_VALUE = 3


if len(sys.argv) < 3:
    print("Отсутствуют параметры", file=sys.stderr)
    sys.exit(ErrorCode.NOT_ENOUGH_ARGUMENTS)
try:
    a = int(sys.argv[1])
except ValueError:
    print("A должно быть целым числом", file=sys.stderr)
    sys.exit(ErrorCode.INVALID_TYPE)
try:
    b = int(sys.argv[2])
except ValueError:
    print("B должно быть целым числом", file=sys.stderr)
    sys.exit(ErrorCode.INVALID_TYPE)
if a <= 0 or b <= 0:
    print("A и B должно быть положительным", file=sys.stderr)
    sys.exit(ErrorCode.INVALID_VALUE)
if a > b:
    print("B должно быть не менее A", file=sys.stderr)
    sys.exit(ErrorCode.INVALID_VALUE)
for n in primelist.prime_list(a, b):
    print(n)
