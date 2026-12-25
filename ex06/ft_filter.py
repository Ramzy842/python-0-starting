# args: function , iterable
# output: apply function on iterable
# iterable types:  list, dict, tuple, and set

def ft_filter(fn, iterable):
    if fn is None:
        it = iter([x for x in iterable if bool(x) is True])
        return it
    for item in iterable:
        if fn(item):
            yield item

def is_even(number):
    return number % 2 == 0

tmp = is_even
print(filter.__doc__)
numbers = [0, 1, 2, 0, 3]
res = filter(tmp, numbers)
my_filter = ft_filter(tmp, numbers)
print(list(res))
print(list(my_filter))