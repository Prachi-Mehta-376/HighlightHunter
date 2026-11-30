import pathlib, cv2, numpy as np
from detector import detect_highlights, DEFAULT_THRESHOLDS
from PIL import Image

path = pathlib.Path('assets/demo/handwritten_style_notes.png')
img = Image.open(path)
print('Image size', img.size, 'mode', img.mode)
# Run detection with current defaults
 detections, masks, annotated = detect_highlights(img, min_area=100, max_aspect=30.0, thresholds=DEFAULT_THRESHOLDS)
print('Detections count', len(detections))
for d in detections:
    print('  detection', d)
# Raw yellow mask and contours before filtering
rgb = np.array(img)
hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
th = DEFAULT_THRESHOLDS['yellow']
mask = cv2.inRange(hsv, np.array(th['lower']), np.array(th['upper']))
# closing
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5,5))
mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
print('Raw yellow contours', len(contours))
for i, cnt in enumerate(contours, 1):
    x, y, w, h = cv2.boundingRect(cnt)
    area = w*h
    aspect = w/float(h) if h!=0 else 0
    reject = []
    if area < 100:
        reject.append('area')
    if w < 20 or h < 10:
        reject.append('size')
    if aspect > 30.0:
        reject.append('aspect')
    print(f'Contour {i}: x={x} y={y} w={w} h={h} area={area} aspect={aspect:.2f} reject={bool(reject)} reason={reject}')
