import sys
from ft_filter import ft_filter

if __name__ == '__main__':
    try:
        if len(sys.argv) != 3:
            raise AssertionError("the arguments are bad")
        try:
            int(sys.argv[1])
        except ValueError:
            pass
        else:
            raise AssertionError("the arguments are bad")
        try:
            num = int(sys.argv[2])
        except ValueError:
            raise AssertionError("argument is not an integer")
    except AssertionError as e:
        print(f"AssertionError: {e}", file=sys.stderr)
        sys.exit(1)

    words = sys.argv[1].split()
    filtered = ft_filter(lambda w: len(w) > num, words)
    res = [w for w in filtered]
    print(res)
