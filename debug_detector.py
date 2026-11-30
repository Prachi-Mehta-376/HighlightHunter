from detector import detect_highlights, DEFAULT_THRESHOLDS
from PIL import Image, ImageStat
import pathlib, sys

def run(path):
    img = Image.open(path)
    print('Image:', path.name, 'size', img.size, 'mode', img.mode)
    detections, masks, annotated = detect_highlights(img, min_area=500, thresholds=DEFAULT_THRESHOLDS)
    print('Detections:', len(detections))
    for d in detections:
        print('  ', d['color'], d['bbox'])
    for color, mask in masks.items():
        print('  mask', color, 'nonzero pixels', (mask>0).sum())

if __name__ == '__main__':
    for p in ['assets/sample_notes.png',
              'assets/demo/yellow_highlights.png',
              'assets/demo/multicolor_highlights.png',
              'assets/demo/long_highlighted_sentences.png',
              'assets/demo/no_highlights.png']:
        run(pathlib.Path(p))
