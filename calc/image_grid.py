from PIL import Image, ImageDraw
import os

def make_contact_sheet(image_paths, output_path, *, tile_size=96, columns=3, padding=8, background=(255, 255, 255)):
    if not image_paths:
        raise ValueError("empty image_paths")
    n = len(image_paths)
    rows = (n + columns - 1) // columns
    width = columns * tile_size + (columns + 1) * padding
    height = rows * tile_size + (rows + 1) * padding
    sheet = Image.new('RGB', (width, height), background)
    for idx, path in enumerate(image_paths):
        with Image.open(path) as img:
            img = img.convert('RGBA')
            # scale so longest side == tile_size
            w, h = img.size
            if w > h:
                new_w = tile_size
                new_h = int(h * tile_size / w)
            else:
                new_h = tile_size
                new_w = int(w * tile_size / h)
            img = img.resize((new_w, new_h), Image.LANCZOS)
            # create tile with background
            tile = Image.new('RGBA', (tile_size, tile_size), background + (255,))
            # paste centered
            x = (tile_size - new_w) // 2
            y = (tile_size - new_h) // 2
            tile.paste(img, (x, y), img)
            # composite
            final_tile = Image.new('RGB', (tile_size, tile_size), background)
            final_tile.paste(tile.convert('RGB'), (0, 0))
            # position on sheet
            row = idx // columns
            col = idx % columns
            px = padding + col * (tile_size + padding)
            py = padding + row * (tile_size + padding)
            sheet.paste(final_tile, (px, py))
    sheet.save(output_path, 'PNG')
