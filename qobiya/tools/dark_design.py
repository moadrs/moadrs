"""Make a light-garment version of a design: cream (#F3E9D2-ish) parts become near-black.
usage: python3 dark_design.py in.png out.png"""
import sys, numpy as np
from PIL import Image
a = np.array(Image.open(sys.argv[1]).convert('RGBA')).astype(float)
t = np.clip((a[..., :3].min(-1) - 60) / 140, 0, 1)[..., None]
a[..., :3] = a[..., :3] * (1 - t) + np.array([20, 20, 20]) * t
Image.fromarray(a.astype('uint8')).save(sys.argv[2])
