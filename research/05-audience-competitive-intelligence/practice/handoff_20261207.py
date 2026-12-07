"""Synthetic consumer readiness; not a provider adapter or authorization gate."""

def view(parts, required, conflict=False):
    if type(conflict) is not bool:
        raise ValueError('conflict must be Boolean')
    if not isinstance(required, list) or not required or any(type(i) is not int or i < 0 for i in required) or len(set(required)) != len(required):
        raise ValueError('required must be nonempty unique nonnegative integer indexes')
    if parts is not None and (not isinstance(parts, list) or any(type(x) is not bool for x in parts)):
        raise ValueError('parts must be Boolean list or None')
    if conflict:
        return 'CONFLICT', None
    if parts is None:
        return 'INVENTORY_UNKNOWN', None
    if any(i >= len(parts) for i in required):
        raise ValueError('required part outside declared inventory')
    prefix = next((i for i, ok in enumerate(parts) if not ok), len(parts))
    if all(parts):
        return 'COMPLETE', prefix
    if all(parts[i] for i in required):
        return 'READABLE', prefix
    return 'PARTIAL', prefix


if __name__ == '__main__':
    p = [True, True, False, True, True]
    cases = [(p,[0,1],False,('READABLE',2)),(p,[3,4],False,('READABLE',2)),
             (p,[2],False,('PARTIAL',2)),(p,list(range(5)),False,('PARTIAL',2)),
             ([True]*5,[0],False,('COMPLETE',5)),(None,[0],False,('INVENTORY_UNKNOWN',None)),
             (p,[0],True,('CONFLICT',None))]
    for a,b,c,want in cases:
        assert view(a,b,c) == want
    bad = [(p,[True]),(p,[]),([], [0]),(p,[-1]),(p,[0,0]),(p,[5]),([1],[0])]
    for a,b in bad:
        try:
            view(a,b)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid input accepted')
    print('14/14 synthetic expectations matched (7 valid, 7 rejected)')
