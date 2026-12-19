"""Exact finite checks for binary witnesses and three-block words."""
from itertools import permutations, product


def windows():
    for k in range(1, 13):
        a = '0' + '10' * k + '0' * (k-1) + '1'
        b = '01' * (k-1) + '00' + '10' * (k-1)
        w = a + b + '1' + '0' * (k-1)
        if len(w) != 8*k-1:
            raise ValueError(k)
        for bits in product(range(2), repeat=k):
            x = '0' + ''.join('1'*bit + '0' for bit in bits)
            for j, bit in enumerate(bits):
                y = '0'*j + '1' + '0'*(k-1-j)
                if square_fits(x+y, w) != (bit == 0):
                    raise ValueError((bits, j))
        print(k, len(w), k * 2**k)


def square_fits(x, w):
    positions = iter(w)
    return all(a in positions for a in x + x)


def quotients(alphabet, w):
    # Each symbol occurs three times, so a root uses it at most once.
    residual = {}
    for size in range(len(alphabet) + 1):
        for letters in permutations(alphabet, size):
            x = ''.join(letters)
            if square_fits(x, w):
                for k in range(size + 1):
                    residual.setdefault(x[:k], set()).add(x[k:])
    # All other prefixes give the empty language, e.g. the prefix aa.
    return {frozenset(s) for s in residual.values()} | {frozenset()}


def check():
    prefixes = ['', 'a', 'b', 'c', 'd', 'aa', 'ab', 'ac', 'ad',
                'ba', 'bc', 'bd', 'ca', 'cd', 'da', 'bcd']
    rows = set()
    for p in prefixes:
        bits = ''.join(str(int(square_fits(p + t, 'abcdabcdabdc')))
                       for t in ['', 'a', 'b', 'c', 'd'])
        print(p or 'eps', bits)
        rows.add(bits)
    if len(rows) != 16:
        raise ValueError('Two prefixes have the same test results')
    print('m  original  swapped')
    for m in range(4, 9):
        v = 'abcdefgh'[:m]
        original = quotients(v, v * 3)
        swapped = quotients(v, v * 2 + v[:-2] + v[-1] + v[-2])
        print(m, len(original), len(swapped))
        if (len(original), len(swapped)) != (m*m - m + 3, m*m):
            raise ValueError('Unexpected quotient count')


if __name__ == '__main__':
    print('bits  length  tests')
    windows()
    check()
