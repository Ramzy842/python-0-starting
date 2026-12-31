def ft_filter(fn, iterable):
    """ Return an iterator yielding those items of iterable for which function(item)
        is true. If function is None, return the items that are true. """
    if fn is None:
        return iter([x for x in iterable if x])
    return iter([x for x in iterable if fn(x)])

ft_filter.__doc__ = filter.__doc__

# def is_even(number):
#     return number is not None and number % 2 == 0


# original = filter( is_even, [None, 0, 1, 2, 3, 4, 5])
# my_filter = ft_filter(is_even, [None, 0, 1, 2, 3, 4, 5])

# print(next(original))
# print(next(my_filter))
# print(next(original))
# print(next(my_filter))
# print(next(original))
# print(next(my_filter))
# print(next(original))
# print(next(my_filter))


# print(filter.__doc__)
# print(ft_filter.__doc__)