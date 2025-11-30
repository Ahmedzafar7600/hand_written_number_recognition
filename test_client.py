"""Create a 28x28 test PNG and POST it to the running API at /images
Retries connection up to a few times while the server starts.
"""
import time
import io
import requests
from PIL import Image

url = 'http://127.0.0.1:8080/images'

# Create a simple black-white 28x28 image (digit-like blob)
im = Image.new('L', (28,28), color=255)
for x in range(8,20):
    for y in range(6,22):
        if (x-14)**2 + (y-14)**2 < 30:
            im.putpixel((x,y), 0)

buf = io.BytesIO()
im.save(buf, format='PNG')
img_bytes = buf.getvalue()

# Try posting with retries
for attempt in range(1, 8):
    try:
        print(f'Attempt {attempt}: POSTing {len(img_bytes)} bytes to', url)
        r = requests.post(url, data=img_bytes, headers={'Content-Type': 'application/octet-stream'}, timeout=10)
        print('Status code:', r.status_code)
        print('Response body:', r.text)
        break
    except requests.exceptions.ConnectionError as e:
        print('Connection error, server may not be up yet. Sleeping 1s...')
        time.sleep(1)
    except Exception as e:
        print('Request failed:', e)
        break
else:
    print('All attempts failed.')
