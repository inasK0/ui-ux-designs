"""Saves each page in source/ as a picture in screens/. Needs: pip install playwright pillow"""
import glob
import os
import re
from PIL import Image
from playwright.sync_api import sync_playwright

os.makedirs('screens', exist_ok=True)
with sync_playwright() as p:
    browser = p.chromium.launch()
    for path in sorted(glob.glob('source/*.html')):
        w, h = map(int, re.search(r'width: (\d+)px; height: (\d+)px', open(path).read()).groups())
        page = browser.new_page(viewport={'width': w, 'height': h}, device_scale_factor=2 if w < 500 else 1)
        page.goto('file://' + os.path.abspath(path), wait_until='networkidle')
        page.evaluate('document.fonts.ready')
        page.screenshot(path='screens/' + os.path.basename(path)[:-5] + '.png')
    browser.close()

sheet = Image.new('RGB', (1920, 720), '#dfe2f2')
for i, name in enumerate(('Main', 'Detail', 'Request', 'Handover', 'Shelf', 'Add')):
    sheet.paste(Image.open(f'screens/{name}.png').convert('RGB').resize((300, 649)), (1920 - (i + 1) * 317, 35))
sheet.save('screens/Overview.png')
