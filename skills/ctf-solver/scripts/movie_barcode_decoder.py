#!/usr/bin/env python3
"""
Movie Barcode Decoder and Cinematographic Palette Analyzer
Extracts chronological color features, detects scene transitions,
calculates duration/aspect ratio scaling, and classifies film palettes.
"""

import sys
import numpy as np
from PIL import Image

def analyze_barcode(image_path):
    img = Image.open(image_path)
    width, height = img.size
    arr = np.array(img)
    
    # Check if horizontally uniform or per-column compressed
    row = arr[0].astype(float)
    diffs = np.linalg.norm(np.diff(row, axis=0), axis=1)
    
    # Detect major scene cuts
    cuts = np.argsort(diffs)[::-1][:15]
    cuts.sort()
    
    # Calculate prominent color regions
    green_mask = (row[:,1] > row[:,0] + 10) & (row[:,1] > row[:,2] + 10)
    white_mask = (row[:,0] > 180) & (row[:,1] > 180) & (row[:,2] > 180)
    orange_mask = (row[:,0] > 140) & (row[:,1] < 100) & (row[:,2] < 60)
    
    results = {
        'size': (width, height),
        'aspect_ratio': width / height,
        'start_rgb': [int(x) for x in row[0]],
        'cuts': [int(c) for c in cuts],
        'green_columns': int(np.sum(green_mask)),
        'white_columns': int(np.sum(white_mask)),
        'orange_columns': int(np.sum(orange_mask)),
    }
    return results

if __name__ == '__main__':
    if len(sys.argv) > 1:
        res = analyze_barcode(sys.argv[1])
        print(res)
    else:
        print('Usage: movie_barcode_decoder.py <image_path>')
