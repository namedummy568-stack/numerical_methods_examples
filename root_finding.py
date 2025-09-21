def bisection_method(f, a, b, tol=1e-6):
    """
    Finds a root of the function f in the interval [a, b] using the bisection method.

    Args:
        f: The function for which to find the root.
        a: The left endpoint of the interval.
        b: The right endpoint of the interval.
        tol: The tolerance for the root.

    Returns:
        The approximate root of the function.

    Raises:
        ValueError: If f(a) and f(b) have the same sign.
    """
    if f(a) * f(b) >= 0:
        raise ValueError("f(a) and f(b) must have opposite signs")

    while (b - a) / 2 > tol:
        c = (a + b) / 2
        if f(c) == 0:
            return c
        elif f(a) * f(c) < 0:
            b = c
        else:
            a = c
    return (a + b) / 2
