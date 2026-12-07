"""Synthetic coverage worksheet; no network or ledger access."""
from fractions import Fraction


def summarize(outcomes):
    if len(outcomes) != 6 or any(x not in ('hit', 'miss', 'failed', 'blocked') for x in outcomes):
        raise ValueError('one classified attempt per fixed query Q01-Q06')
    def group(rows):
        n, h = len(rows), rows.count('hit')
        valid = h + rows.count('miss')
        return {'planned': n, 'observed': valid, 'hits': h,
                'failed': rows.count('failed'), 'blocked': rows.count('blocked'),
                'rate': Fraction(h, valid) if valid else None,
                'coverage': Fraction(valid, n),
                'lower': Fraction(h, n), 'upper': Fraction(h+n-valid, n)}
    return {'unbranded': group(outcomes[:4]), 'branded': group(outcomes[4:]), 'total': group(outcomes)}


if __name__ == '__main__':
    s = summarize(['hit', 'miss', 'failed', 'failed', 'hit', 'hit'])
    assert s['total']['rate'] == Fraction(3, 4)
    assert s['total']['coverage'] == Fraction(2, 3)
    assert (s['total']['lower'], s['total']['upper']) == (Fraction(1, 2), Fraction(5, 6))
    assert s['unbranded']['rate'] == Fraction(1, 2)
    assert summarize(['blocked']*6)['total']['rate'] is None
    assert summarize(['miss']*6)['total']['upper'] == 0
    for bad in (['hit']*5, ['hit']*5+['unknown']):
        try:
            summarize(bad)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid input accepted')
    print(s)
