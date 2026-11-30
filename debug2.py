from detector import detect_highlights, DEFAULT_THRESHOLDS
from PIL import Image
import pathlib, cv2, numpy as np

def analyze(path):
    img = Image.open(path)
    print('Image:', path.name, 'size', img.size, 'mode', img.mode)
    # get masks and counts directly similar to detector
    rgb = np.array(img)
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    for colour, th in DEFAULT_THRESHOLDS.items():
        if colour == 'pink':
            mask1 = cv2.inRange(hsv, np.array(th['lower1']), np.array(th['upper1']))
            mask2 = cv2.inRange(hsv, np.array(th['lower2']), np.array(th['upper2']))
            mask = cv2.bitwise_or(mask1, mask2)
        else:
            mask = cv2.inRange(hsv, np.array(th['lower']), np.array(th['upper']))
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5,5))
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        print(f'  {colour}: contours raw {len(contours)} nonzero pixels {(mask>0).sum()}')
        # apply same filter
        filtered = []
        for cnt in contours:
            x,y,w,h = cv2.boundingRect(cnt)
            area = w*h
            if area < 500: continue
            if w < 20 or h < 10: continue
            aspect = w/float(h)
            if aspect > 30.0: continue
            filtered.append((x,y,w,h))
        print('    after filter', len(filtered))
    # also run detector function
    det, masks, ann = detect_highlights(img, min_area=500, thresholds=DEFAULT_THRESHOLDS)
    print('Detector returns', len(det), 'detections')

if __name__ == '__main__':
    for p in ['assets/demo/yellow_highlights.png','assets/demo/multicolor_highlights.png','assets/demo/long_highlighted_sentences.png']:
        analyze(pathlib.Path(p))
