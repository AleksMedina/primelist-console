from enum import IntEnum
import sys
import primelist


class ErrorCode(IntEnum):
    NO_ERROR = 0
    NOT_ENOUGH_ARGUMENTS = 1
    INVALID_TYPE = 2
    INVALID_VALUE = 3


try:
    if len(sys.argv) < 3:
        raise IndexError("Параметры отсутствуют")
    try:
        a = int(sys.argv[1])
    except ValueError:
        raise TypeError("A должно быть целым числом")
    try:
        b = int(sys.argv[2])
    except ValueError:
        raise TypeError("B должно быть целым числом")
    for n in primelist.prime_list(a, b):
        print(n)
except IndexError as e:
    print(e, file=sys.stderr)
    sys.exit(ErrorCode.NOT_ENOUGH_ARGUMENTS)
except TypeError as e:
    print(e, file=sys.stderr)
    sys.exit(ErrorCode.INVALID_TYPE)
except ValueError as e:
    print(e, file=sys.stderr)
    sys.exit(ErrorCode.INVALID_VALUE)
