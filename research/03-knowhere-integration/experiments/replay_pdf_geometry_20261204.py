"""Reconstruct the historical eleven-page synthetic geometry experiment.

Optional research dependency: PyMuPDF 1.26.7; no vendor calls or persisted PDF.
Run with the archived evidence JSON as the sole argument.
"""
import argparse
import json
import platform
from pathlib import Path


def measure(receipt):
    import pymupdf as fitz

    probe = receipt['pdf_experiment']
    placements = probe['replay_inputs']
    layouts = {**placements, 'empty': [], 'digital-large-image': placements['full'],
               'invisible-layer': placements['full'], 'text-only': []}
    image = fitz.Pixmap(fitz.csRGB, 10, 10, bytes([30, 80, 120] * 100), False)
    png = image.tobytes('png')
    with fitz.open() as doc:
        for expected in probe['rows']:
            name = expected[0]
            page = doc.new_page(width=100, height=100)
            for box in layouts[name]:
                page.insert_image(fitz.Rect(box), stream=png, keep_proportion=False)
            if name in ('digital-large-image', 'invisible-layer', 'text-only'):
                page.insert_text((10, 20), 'Example', fontsize=10,
                                 render_mode=3 if name == 'invisible-layer' else 0)
        data = doc.tobytes()
    actual = []
    with fitz.open(stream=data, filetype='pdf') as doc:
        for expected, page in zip(probe['rows'], doc):
            name = expected[0]
            info = page.get_image_info()
            boxes = set()
            for row in info:
                rect = fitz.Rect(row['bbox']) & page.rect
                if not rect.is_empty:
                    boxes.add(tuple(rect))
            xs = sorted({x for box in boxes for x in (box[0], box[2])})
            ys = sorted({y for box in boxes for y in (box[1], box[3])})
            union = sum((x1-x0)*(y1-y0)
                        for x0, x1 in zip(xs, xs[1:])
                        for y0, y1 in zip(ys, ys[1:])
                        if any(b[0] <= x0 and x1 <= b[2] and b[1] <= y0 and y1 <= b[3]
                               for b in boxes))
            area = page.rect.get_area()
            capped = min(1, sum((b[2]-b[0])*(b[3]-b[1]) for b in boxes)/area)
            trace = page.get_texttrace()
            visible = sum(len(t['chars']) for t in trace if t['type'] != 3)
            invisible = sum(len(t['chars']) for t in trace if t['type'] == 3)
            actual.append([name, len(info), len(page.get_images()), len(boxes),
                           capped, union/area, visible, invisible])
    return {'python': platform.python_version(), 'pymupdf': fitz.__version__,
            'rows': actual, 'matched': sum(x == y for x, y in zip(actual, probe['rows'])),
            'total': len(probe['rows'])}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('evidence', type=Path)
    args = parser.parse_args()
    result = measure(json.loads(args.evidence.read_text(encoding='utf-8')))
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result['matched'] == result['total'] else 1)
