def ft_filter(fn, iterable):
    """ Return an iterator yielding those items of iterable
        for which function(item) is true. If function is None,
        return the items that are true. """
    if fn is None:
        return iter([x for x in iterable if x])
    return iter([x for x in iterable if fn(x)])


ft_filter.__doc__ = filter.__doc__
