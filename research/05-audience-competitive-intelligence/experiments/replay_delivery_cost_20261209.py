"""December 9 synthetic evidence-delivery cost worksheet; no network or vendor execution."""
from base64 import b64encode

def compare(count, image_bytes, reference_bytes, opened):
    if any(type(v) is not int for v in (count, image_bytes, reference_bytes, opened)):
        raise ValueError('integers required')
    if count < 1 or image_bytes < 1 or reference_bytes < 0 or not 0 <= opened <= count:
        raise ValueError('invalid count, size or opened images')
    encoded = 4 * ((image_bytes + 2) // 3)
    full = count * encoded
    deferred = count * reference_bytes + opened * encoded
    return full, deferred, full - deferred

assert len(b64encode(b'x' * 262144)) == 349528
for opened, expected in [
    (0, (6990560, 2000, 6988560)),
    (5, (6990560, 1749640, 5240920)),
    (20, (6990560, 6992560, -2000)),
]:
    result = compare(20, 262144, 100, opened)
    assert result == expected
    print(opened, result)

for bad in [(0, 1, 1, 0), (2, 1, 1, 3), (2, True, 1, 0), (2, 1, -1, 0)]:
    try:
        compare(*bad)
    except ValueError:
        pass
    else:
        raise AssertionError(bad)

def compare_transport(count, image_bytes, reference_bytes, opened, *, followup='base64'):
    full, _, _ = compare(count, image_bytes, reference_bytes, opened)
    if followup not in ('base64', 'binary'):
        raise ValueError('unsupported follow-up encoding')
    later = 4 * ((image_bytes + 2) // 3) if followup == 'base64' else image_bytes
    deferred = count * reference_bytes + opened * later
    return full, deferred, full - deferred

for opened, expected in [
    (0, (6990560, 2000, 6988560)),
    (5, (6990560, 1312720, 5677840)),
    (20, (6990560, 5244880, 1745680)),
]:
    result = compare_transport(20, 262144, 100, opened, followup='binary')
    assert result == expected
    print('binary', opened, result)

assert compare_transport(20, 262144, 100, 20) == (6990560, 6992560, -2000)
try:
    compare_transport(20, 262144, 100, 5, followup='unknown')
except ValueError:
    pass
else:
    raise AssertionError('encoding accepted')
