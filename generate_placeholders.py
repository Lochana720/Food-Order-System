"""
Generate small placeholder images used by the demo DB entries.
Run once from project root (after init_dbs.py if you like).
"""
import os
import base64

PNG_1x1_BASE64 = (
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR4nGNgYAAAAAMAASsJTYQAAAAASUVORK5CYII="
)

FILES = [
    ('static/restaurants', 'TLY_demo_rest.jpg'),
    ('static/dish', 'TLY_demo_rest_Sample Dish.jpg'),
    ('static/restaurants', 'placeholder_rest.jpg'),
    ('static/dish', 'placeholder_dish.jpg'),
]

root = os.path.dirname(os.path.abspath(__file__))

for folder, name in FILES:
    out_dir = os.path.join(root, folder)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, name)
    with open(path, 'wb') as f:
        f.write(base64.b64decode(PNG_1x1_BASE64))
    print('Wrote', path)

print('\nPlaceholder images created. You can replace them with real images later.')
